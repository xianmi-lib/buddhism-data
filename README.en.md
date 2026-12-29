# buddhism-data — Xianmi Library Buddhist Database (Public Snapshots)

**Language / 语言**: [简体中文](README.md) | English

Public release-snapshot repository for the [**Xianmi Library Buddhist Texts & Transmission Atlas**](https://www.xianmi.co/buddhism/) ([English Overview](https://www.xianmi.co/en/)). This repository publishes **versioned JSON data snapshots**, JSON Schemas, and licensing metadata for research, citation, and community collaboration. Interactive maps, timeline views, and online browsing are available at <https://www.xianmi.co/buddhism/>.

## Data Packages (`data/`)

| File | Scope | Scale (v0.2 Snapshot) |
| :--- | :--- | :--- |
| `core-v0.1.json` | Shared core registry: persons, places, and bibliographic sources | 4,397 persons (160 deprecated) · 160 places · 300 sources |
| `texts-v0.1.json` | Multi-canon catalogue (Taisho, Manji Xuzang, Pali, Kangyur, Tengyur) + cross-canon parallels + Buddhist terminology | 16,017 works · 3,442 parallels · 5,030 terms (690 with Tibetan Wylie, including 628 from `S-DILA-MVP`; see license exception below) |
| `history-v0.1.json` | Schools, traditions, lineages, and historical relationships (early Nikayas, Chinese, Tibetan, Theravada) | 96 traditions · 46 events · 1,861 relations · 2,179 assertions |
| `chronology-v0.1.json` | Chronology base: Chinese reign eras, Buddhist Era (BE), and Tibetan Rabjung cycles | 1,315 Chinese eras + 3 BE + 2 Rabjung |
| `periods-v0.1.json` | Regional historical period reference table (shared by person `active_period` and event intervals) | 90 periods |
| `backbone-v0.2.json` | Transmission event backbone (Atlas Profile) | 68 works · 72 text versions · 6 artifacts · 100 events · 73 case studies |
| `samples-v0.1.json` / `samples-texts-v0.1.json` | Hand-crafted Atlas / Texts Profile schema examples | 12 cases · 5 text samples |
| `schema-*.json` | JSON Schemas (Draft 2020-12): `core`, `texts`, `history`, `chronology`, `atlas` (`periods-v0.1.json` is validated as a reference table; `activePeriod` is defined in `schema-core`) | 5 schemas |

## Data Discipline & Usage Notes

- **Source-backed assertions**: Every public factual field carries provenance assertions (`source_ids` / `assertion_ids` with citation, URL, locator, and access date). Evidence grades such as `traditional_account` and `modern_scholarship` are explicitly distinguished so hagiographical traditions are never conflated with contemporaneous historical evidence.
- **No fabricated values**: Unknown dates and coordinates are `null` rather than guessed for display; CE/BCE chronology has no year `0`.
- **Inferred `active_period`**: Person `active_period` entries reference `periods-v0.1.json` and include a `derivation` method (`life_date_mapping`, `colophon_dynasty`, `relation_envelope`, or `manual_hint`) with supporting basis — treat these as inferred intervals rather than direct primary-source dates.
- **Working draft status**: `source_checked` reflects internal editorial spot-checking rather than external peer review; please retain this caveat when citing.
- **Tombstoned deprecated entities**: Deprecated entries remain in the dataset (`deprecated: true`, append-only) — including absorbed duplicates (`reason: "absorbed"`, `absorbed_by` pointing to the surviving entity) and extraction stubs. Filter or resolve deprecated IDs before downstream analysis.
- **External references**: External sources referenced by the dataset remain subject to their own terms (e.g., Wikidata coordinates CC0; CBETA colophon metadata under CBETA site terms; copyrighted books are cited by locator only without reproducing text).

## License

Overall dataset license: [**CC BY 4.0**](LICENSE) — free to cite, redistribute, and build upon (including commercially) with attribution and snapshot version. Suggested citation:

> Xianmi Library Buddhist Database (xianmi.co/buddhism), `buddhism-data` snapshot `<version or commit>`

If you use the Tibetan Wylie terminology subset (`S-DILA-MVP`), you must also comply with the exception below.

### Exception: Tibetan Wylie Subset (CC BY-NC-SA 4.0)

> While this database is generally licensed under CC BY 4.0, the `tibetan_wylie` fields in `texts-v0.1.json` terms tagged with source `S-DILA-MVP` carry the **CC BY-NC-SA 4.0** license.

This subset (628 entries in v0.2, machine-filterable via `provenance.source_ids` containing `S-DILA-MVP`) is derived from the Mahavyutpatti TEI P5 digital edition published by the **Dharma Drum Institute of Liberal Arts (DILA)** Buddhist Authority Database:

- **License**: CC BY-NC-SA 4.0 (Attribution-NonCommercial-ShareAlike 4.0 International; the underlying 9th-century Sanskrit–Tibetan–Chinese lexicon is public domain). Redistributing this subset or derivatives containing it — and any commercial use — must respect the NC and SA terms.
- **Required Attribution**: Tibetan Wylie terminology equivalents in `texts-v0.1.json` are sourced from the Mahāvyutpatti TEI P5 digital edition published by the Dharma Drum Institute of Liberal Arts (DILA) Buddhist Authority Database (<https://glossaries.dila.edu.tw/>), licensed under CC BY-NC-SA 4.0. We gratefully acknowledge DILA's contribution to Buddhist digital humanities.

## Release History

This repository publishes milestone snapshots with git tags and changelogs:

- **v0.2 (2026-11-07)**: Completed Core identity deduplication (89 duplicate pairs absorbed) and text date fixes; added `periods-v0.1.json`.
  - `core-v0.1.json`: persons 4,396 → 4,397, sources 299 → 300; `deprecated` 67 → 160 (`absorbed` 110, `misextracted_residue` 48, `orphan_stub` 2); added `active_period` for 1,248 persons.
  - `texts-v0.1.json`: non-empty Tibetan Wylie terms 62 → 690 (including 628 `S-DILA-MVP` entries under CC BY-NC-SA 4.0); totals unchanged (16,017 works / 3,442 parallels / 5,030 terms).
  - `history-v0.1.json`: relations 1,863 → 1,861, assertions 2,181 → 2,179 (updated for merged person IDs).
  - `schema-core-v0.1.json`: added `activePeriod` definition and `person.active_period` field.
  - `periods-v0.1.json`: new 90-entry regional historical period reference table.
  - All other 8 files (`backbone`, `chronology`, `samples` × 2, and remaining schemas) unchanged from v0.1.
- **v0.1 (2026-11-03)**: Initial public snapshot (Core, Texts, History, and Chronology packages + 5 JSON Schemas + backbone and samples).
