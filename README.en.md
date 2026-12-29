# buddhism-data — Xianmi Library Buddhist Database (Public Snapshots)

**Language / 语言**: [简体中文](README.md) | English

Public release-snapshot repository for the [**Xianmi Library Buddhist Texts & Transmission Atlas**](https://www.xianmi.co/buddhism/) ([English Overview](https://www.xianmi.co/en/)). This repository publishes **versioned JSON data snapshots**, Draft 2020-12 JSON Schemas, checksums, and licensing metadata for research, citation, and community collaboration. Interactive maps, 3D relief views, historical timelines, and sharded web downloads are available at <https://www.xianmi.co/buddhism/>.

## Data Packages (`data/`)

| File | Scope | Scale (`v0.3.0` Snapshot) |
| :--- | :--- | :--- |
| `core-v0.1.json` | Shared core registry: persons, places, and bibliographic sources | 4,443 persons (4,258 active · 185 deprecated · 1,272 `active_period`) · 162 places · 304 sources |
| `texts-v0.1.json` | Five-canon catalogue (Taishō, Manji Xuzang, Pāli Tipiṭaka, Derge Kangyur, Derge Tengyur) + cross-canon parallels + Buddhist terminology | 16,017 works · 3,442 parallels · 5,030 terms (4,967 with `first_seen_in` · 690 with Tibetan Wylie, including 628 `S-DILA-MVP`; see license exception below) |
| `history-v0.1.json` | Schools, traditions, lineages, and historical/transmission events | 96 traditions · 8,945 events (46 curated + 20 historiography `E-HS-*` + 8,879 colophon-derived `E-TL-*`/`E-TF-*`) · 1,860 relations · 11,077 assertions |
| `chronology-v0.1.json` | Chronology base: Chinese reign eras, Buddhist Era (BE), and Tibetan Rabjung cycles | 1,315 Chinese eras + 3 BE rules + 2 Rabjung rules |
| `periods-v0.1.json` | Regional historical period reference table (shared by `active_period` and event intervals) | 91 periods |
| `backbone-v0.2.json` | Transmission event backbone (Atlas Profile) | 68 works · 72 text versions · 6 witnesses · 100 events · 73 case studies |
| `samples-v0.1.json` / `samples-texts-v0.1.json` | Hand-crafted Atlas / Texts Profile schema examples | 12 cases · 5 text samples |
| `schema-*.json` | Complete Draft 2020-12 JSON Schemas: `core`, `texts`, `history`, `chronology`, `periods`, `atlas` | 6 schemas |

> **Relation to Web Downloads**: Because edge static hosting caps individual files at 25 MiB, `/buddhism/` serves `texts-v0.1.json` (~26 MB) as 7 scoped shards plus `texts-v0.1.index.json`. This repository distributes the complete unsharded authoritative JSON package together with `SHA256SUMS.txt`; both are record-identical.

## Data Discipline & Usage Notes

- **Source-backed assertions**: Every public factual field carries provenance assertions (`source_ids` / `assertion_ids` with citation, URL, locator, and access date). Evidence grades (`traditional_account`, `catalogue_metadata`, `modern_scholarship`, `editorial_inference`, etc.) are explicitly separated so hagiography is never conflated with contemporaneous evidence.
- **No fabricated values**: Unknown dates and coordinates remain `null` rather than guessed for display; CE/BCE chronology has no year `0`.
- **Event tiers**: `history-v0.1.json` contains three explicitly prefixed event tiers — 46 curated milestones, 20 primary-source historiography events (`E-HS-*`), and 8,879 colophon-derived translation/textual-formation events (`E-TL-*`/`E-TF-*`, of which 5,533 conservatively carry `date: null` where colophons lack date anchors or span conflicting periods).
- **Earliest attestation (`first_seen_in`) & inferred `active_period`**: `first_seen_in` (4,967 terms) reflects the earliest literal occurrence in the CBETA XML P5 Taishō corpus (`editorial_inference`), not the historical origin of a doctrine. Person `active_period` entries reference `periods-v0.1.json` with explicit `derivation` methods and represent broad historical period buckets rather than personal lifespans.
- **Tombstoned deprecated entities**: Deprecated entries remain append-only (`deprecated: true`, never deleted or renumbered) — including absorbed duplicates (`reason: "absorbed"`, `absorbed_by` pointing to the surviving entity) and extraction stubs. Filter or resolve deprecated IDs before downstream analysis.
- **Working draft status**: `source_checked` reflects internal editorial verification rather than external peer review; please retain this caveat when citing.
- **External references**: External sources referenced by the dataset remain governed by their own terms (Wikidata / SuttaCentral / BDRC metadata CC0; CBETA under CBETA terms; copyrighted reference works cited by locator only without reproducing text).

## Verification

A self-contained offline validation script (Python 3.10+ and `jsonschema>=4.19`) checks `SHA256SUMS.txt`, validates all 8 data packages against all 6 Draft 2020-12 JSON Schemas, verifies zero active references to deprecated entities, and checks DILA subset filterability:

```bash
python3 scripts/validate.py
```

## License & Citation

Overall dataset license: [**CC BY 4.0**](LICENSE) — free to cite, redistribute, and build upon (including commercially) with attribution and snapshot version. Machine-readable citation metadata is provided in [CITATION.cff](CITATION.cff). Suggested citation:

> Xianmi Library Buddhist Database (xianmi.co/buddhism), `buddhism-data` snapshot `v0.3.0`

If you use the Tibetan Wylie terminology subset (`S-DILA-MVP`), you **must also comply** with the exception below and in [NOTICE](NOTICE).

### Exception: Tibetan Wylie Subset (CC BY-NC-SA 4.0)

> While this database is generally licensed under CC BY 4.0, the `languages.tibetan_wylie` fields in `data/texts-v0.1.json` terms tagged with source `S-DILA-MVP` carry the **CC BY-NC-SA 4.0** license (full statement in [NOTICE](NOTICE)).

This subset (628 entries in `v0.3.0`, machine-filterable via `provenance.source_ids` containing `S-DILA-MVP`) is derived from the Mahāvyutpatti TEI P5 digital edition published by the **Dharma Drum Institute of Liberal Arts (DILA)** Buddhist Authority Database:

- **License**: CC BY-NC-SA 4.0 (Attribution-NonCommercial-ShareAlike 4.0 International; the 9th-century Sanskrit–Tibetan–Chinese lexicon itself is public domain). Redistributing this subset or derivatives containing it — and any commercial use — must respect the NC and SA terms.
- **Required Attribution**: Tibetan Wylie terminology equivalents in `texts-v0.1.json` are sourced from the Mahāvyutpatti TEI P5 digital edition published by the Dharma Drum Institute of Liberal Arts (DILA) Buddhist Authority Database (<https://glossaries.dila.edu.tw/>), licensed under CC BY-NC-SA 4.0. We gratefully acknowledge DILA's contribution to Buddhist digital humanities.

## Release History

See [CHANGELOG.md](CHANGELOG.md) for full details:

- **`v0.3.0` (2026-12-29)**: Completed full homonym disambiguation across 12+ conflated historical persons and lineage fixes (29 new disambiguated persons, `P-0133` absorbed into `P-B10`, Jingzhong Shenhui separated from Heze Shenhui, 24 round-2 merges, 15 IAST translators); populated 4,967 `first_seen_in` CBETA attestations; expanded `history_events` to 8,945 with full adversarial-review closure (F01–F11); added `schema-periods-v0.1.json` and `PERIOD-CN-WUYUE`; split `LICENSE` / `NOTICE` for clean CC-BY-4.0 detection; added `CITATION.cff`, `datapackage.json`, `SHA256SUMS.txt`, and CI validation.
- **`v0.2` (2026-11-07)**: Core identity deduplication (89 duplicate pairs absorbed), Tibetan Wylie enrichment (690 entries, 628 DILA `S-DILA-MVP` with NC-SA notice), `periods-v0.1.json`, and `person.active_period`.
- **`v0.1` (2026-11-03)**: Initial public snapshot (Core, Texts, History, Chronology packages + 5 JSON Schemas + backbone and samples).
