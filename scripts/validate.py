#!/usr/bin/env python3
"""Self-contained validator for the buddhism-data public snapshot repository.

Checks:
  1. SHA256SUMS.txt integrity for every file under data/;
  2. JSON Schema (Draft 2020-12) offline validation for all 8 data packages
     against all 6 schemas in data/schema-*.json;
  3. Core ID uniqueness, deprecated.absorbed_by closure, and zero active
     references to deprecated person IDs across texts/history/backbone/samples;
  4. DILA Tibetan Wylie (S-DILA-MVP) machine-filterable subset integrity;
  5. Public boundary hygiene (zero private/local paths).

Usage:
  python3 scripts/validate.py
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
import referencing
from referencing.jsonschema import DRAFT202012

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

SCHEMA_PAIRS = (
    ("core-v0.1.json", "schema-core-v0.1.json"),
    ("texts-v0.1.json", "schema-texts-v0.1.json"),
    ("samples-texts-v0.1.json", "schema-texts-v0.1.json"),
    ("history-v0.1.json", "schema-history-v0.1.json"),
    ("chronology-v0.1.json", "schema-chronology-v0.1.json"),
    ("periods-v0.1.json", "schema-periods-v0.1.json"),
    ("backbone-v0.2.json", "schema-atlas-v0.1.json"),
    ("samples-v0.1.json", "schema-atlas-v0.1.json"),
)

FORBIDDEN_PATTERNS = (
    re.compile(r"/home/[A-Za-z0-9_-]+/"),
    re.compile(r"/Users/[A-Za-z0-9_-]+/"),
    re.compile(r"file://"),
    re.compile(r"(?:^|[\s\"'])[A-Za-z]:\\\\"),
)


def check_datapackage() -> list[str]:
    errors: list[str] = []
    dp_path = ROOT / "datapackage.json"
    if not dp_path.is_file():
        return ["missing datapackage.json"]
    try:
        pkg = json.loads(dp_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"datapackage.json invalid JSON: {exc}"]
    listed = set()
    for res in pkg.get("resources", []):
        rel = res.get("path", "")
        listed.add(rel)
        target = ROOT / rel
        if not target.is_file():
            errors.append(f"datapackage resource missing: {rel}")
            continue
        raw = target.read_bytes()
        if res.get("bytes") != len(raw):
            errors.append(f"datapackage bytes mismatch for {rel}: {res.get('bytes')} != {len(raw)}")
        expected_hash = f"sha256:{hashlib.sha256(raw).hexdigest()}"
        if res.get("hash") != expected_hash:
            errors.append(f"datapackage hash mismatch for {rel}")
        schema_rel = res.get("jsonSchema")
        if schema_rel and not (ROOT / schema_rel).is_file():
            errors.append(f"datapackage jsonSchema missing: {schema_rel}")
    actual_files = {f"data/{p.name}" for p in DATA.glob("*.json")}
    for extra in sorted(actual_files - listed):
        errors.append(f"data file missing from datapackage.json: {extra}")
    return errors


def check_checksums() -> list[str]:
    errors: list[str] = []
    sums = ROOT / "SHA256SUMS.txt"
    if not sums.is_file():
        return ["missing SHA256SUMS.txt"]
    expected_files = set()
    for line in sums.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, rel = line.split(None, 1)
        rel = rel.strip()
        expected_files.add(rel)
        target = ROOT / rel
        if not target.is_file():
            errors.append(f"checksum target missing: {rel}")
            continue
        actual = hashlib.sha256(target.read_bytes()).hexdigest()
        if actual != digest:
            errors.append(f"checksum mismatch for {rel}: expected {digest}, got {actual}")
    actual_files = {f"data/{p.name}" for p in DATA.glob("*.json")}
    for extra in sorted(actual_files - expected_files):
        errors.append(f"data file missing from SHA256SUMS.txt: {extra}")
    return errors


def check_schemas() -> tuple[list[str], dict[str, dict]]:
    errors: list[str] = []
    schemas: dict[str, dict] = {}
    resources = []
    for sp in sorted(DATA.glob("schema-*.json")):
        schema = json.loads(sp.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        schemas[sp.name] = schema
        resources.append((schema["$id"], DRAFT202012.create_resource(schema)))
    registry = referencing.Registry().with_resources(resources)

    loaded: dict[str, dict] = {}
    for data_name, schema_name in SCHEMA_PAIRS:
        data = json.loads((DATA / data_name).read_text(encoding="utf-8"))
        loaded[data_name] = data
        validator = Draft202012Validator(
            schemas[schema_name], registry=registry, format_checker=FormatChecker()
        )
        errs = sorted(validator.iter_errors(data), key=lambda e: list(e.path))
        if errs:
            first = errs[0]
            path = "/".join(map(str, first.path))
            errors.append(f"{data_name} vs {schema_name}: {len(errs)} error(s); first at {path}: {first.message}")
    return errors, loaded


def check_semantics(loaded: dict[str, dict]) -> list[str]:
    errors: list[str] = []
    core = loaded["core-v0.1.json"]
    persons = {p["id"]: p for p in core["persons"]}
    if len(persons) != len(core["persons"]):
        errors.append("duplicate person IDs in core-v0.1.json")

    deprecated_ids = {p["id"] for p in core["persons"] if p.get("deprecated")}
    for p in core["persons"]:
        dep = p.get("deprecated")
        if not dep:
            continue
        if p.get("active_period") is not None:
            errors.append(f"deprecated person {p['id']} must not carry active_period")
        if dep["reason"] == "absorbed":
            tgt = dep.get("absorbed_by")
            if not tgt or tgt not in persons or tgt in deprecated_ids:
                errors.append(f"invalid absorbed_by on {p['id']}: {tgt}")
        elif dep.get("absorbed_by") is not None:
            errors.append(f"non-absorbed deprecated person {p['id']} must not set absorbed_by")

    # Zero active references to deprecated persons across profile packages
    def walk(obj, pkg_name: str, path: str):
        if isinstance(obj, dict):
            for k, v in obj.items():
                if isinstance(v, str) and v in deprecated_ids:
                    errors.append(f"{pkg_name}: active reference to deprecated {v} at {path}.{k}")
                else:
                    walk(v, pkg_name, f"{path}.{k}")
        elif isinstance(obj, list):
            for idx, item in enumerate(obj):
                walk(item, pkg_name, f"{path}[{idx}]")

    for name in ("texts-v0.1.json", "history-v0.1.json", "backbone-v0.2.json", "samples-v0.1.json"):
        walk(loaded[name], name, name)

    # DILA Tibetan Wylie subset filterability check
    texts = loaded["texts-v0.1.json"]
    dila_terms = [
        t for t in texts["terms"]
        if "S-DILA-MVP" in ((t.get("provenance") or {}).get("source_ids") or [])
    ]
    dila_empty = [t["id"] for t in dila_terms if not (t.get("languages") or {}).get("tibetan_wylie")]
    if dila_empty:
        errors.append(f"S-DILA-MVP tagged terms with empty tibetan_wylie: {dila_empty[:5]}")
    if len(dila_terms) == 0:
        errors.append("S-DILA-MVP subset unexpectedly empty")
    return errors


def check_boundary() -> list[str]:
    errors: list[str] = []
    for p in sorted(DATA.glob("*.json")):
        txt = p.read_text(encoding="utf-8")
        for pat in FORBIDDEN_PATTERNS:
            m = pat.search(txt)
            if m:
                line = txt.count("\n", 0, m.start()) + 1
                errors.append(f"data/{p.name}:{line} matched forbidden pattern `{pat.pattern}`")
    return errors


def main() -> int:
    all_errors: list[str] = []

    c_errs = check_checksums()
    print(f"{'PASS' if not c_errs else 'FAIL'} checksums (SHA256SUMS.txt)")
    all_errors.extend(c_errs)

    dp_errs = check_datapackage()
    print(f"{'PASS' if not dp_errs else 'FAIL'} Frictionless manifest (datapackage.json)")
    all_errors.extend(dp_errs)

    s_errs, loaded = check_schemas()
    print(f"{'PASS' if not s_errs else 'FAIL'} JSON Schemas ({len(SCHEMA_PAIRS)} packages against 6 Draft 2020-12 schemas)")
    all_errors.extend(s_errs)

    if not s_errs:
        sem_errs = check_semantics(loaded)
        print(f"{'PASS' if not sem_errs else 'FAIL'} cross-package semantics & DILA subset integrity")
        all_errors.extend(sem_errs)

    b_errs = check_boundary()
    print(f"{'PASS' if not b_errs else 'FAIL'} public boundary hygiene")
    all_errors.extend(b_errs)

    if all_errors:
        for err in all_errors[:20]:
            print(f"ERROR: {err}", file=sys.stderr)
        if len(all_errors) > 20:
            print(f"... and {len(all_errors) - 20} more error(s)", file=sys.stderr)
        return 1

    core = loaded["core-v0.1.json"]
    texts = loaded["texts-v0.1.json"]
    hist = loaded["history-v0.1.json"]
    periods = loaded["periods-v0.1.json"]
    dep_n = sum(1 for p in core["persons"] if p.get("deprecated"))
    fs_n = sum(1 for t in texts["terms"] if t.get("first_seen_in"))
    wylie_n = sum(1 for t in texts["terms"] if (t.get("languages") or {}).get("tibetan_wylie"))
    dila_n = sum(
        1 for t in texts["terms"]
        if (t.get("languages") or {}).get("tibetan_wylie")
        and "S-DILA-MVP" in ((t.get("provenance") or {}).get("source_ids") or [])
    )
    print(
        f"SUMMARY: persons={len(core['persons'])} (deprecated={dep_n}), places={len(core['places'])}, "
        f"sources={len(core['sources'])}, works={len(texts['works'])}, parallels={len(texts['parallel_links'])}, "
        f"terms={len(texts['terms'])} (first_seen_in={fs_n}, wylie={wylie_n}, S-DILA-MVP={dila_n}), "
        f"traditions={len(hist['traditions'])}, events={len(hist['history_events'])}, "
        f"relations={len(hist['relations'])}, assertions={len(hist['assertions'])}, periods={len(periods['periods'])}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
