# Changelog / 更新日志

All notable public snapshot releases of `buddhism-data` are documented in this file.

## v0.3.0 — 2026-12-29

Major data quality closure, identity disambiguation, full-text terminology attestation, transmission event expansion, schema completeness, and open-data packaging upgrade.

### Core Registry (`data/core-v0.1.json`, `data/periods-v0.1.json`, `data/schema-periods-v0.1.json`)
- **Identity disambiguation & splits (`ruling:fix-round3-2026-12`)**:
  - Completed full homonym disambiguation across 12+ multi-era conflated person entries (`P-0094` Zhiyan, `P-0133`/`P-B10` Bodhiruci vs `P-0064` Bodhiruci II, `P-0232` Fahai, `P-0062` Fazang, `P-0152` Fayun, `P-0176` Huiguang, `P-0183` Fazhao, `P-0327` Zhiguang, `P-0090` Dao'an, `P-0189` Daotai, `P-0192` Shouyi, `P-0367` Keqin, `P-0373` Yuanwu), plus `P-B51` Tetsugen Dōkō vs Tang Daoguang and 8 biographical/lineage homonym splits. Minted 29 disambiguated person entities (`P-4359`–`P-4387`), absorbed `P-0133` into `P-B10`, and normalized `P-0545` (`寶貴合` → `寶貴`).
  - Incorporated identity round-2 merges (`ruling:fix-round2-2026-11`: 24 confirmed duplicate pairs absorbed, `P-4003` label fix `禪清皎` → `北禪清皎`), 15 IAST Tibetan-canon translator entities (`P-4342`–`P-4356` with BDRC external IDs), and 2 historiography-evidenced persons (`P-4357` Dharmakāla, `P-4358` Zhimeng).
  - Net Core scale: **4,443** persons (4,258 active, 185 deprecated: 135 absorbed, 48 misextracted_residue, 2 orphan_stub; 1,272 with `active_period`), **162** places (+`PL-XIANGYANG`, `PL-PINGCHENG`), **304** sources.
- **Periods reference & dedicated JSON Schema**:
  - Added `PERIOD-CN-WUYUE` (吳越, 907–978 CE; total **91** periods) to fix regional period attribution for Five Dynasties Hangzhou/Yuezhou monks (`P-2766` Yong'an, `P-4385` Jingshan Faji).
  - Added dedicated Draft 2020-12 **`data/schema-periods-v0.1.json`** and fixed `periods-v0.1.json`'s `$schema` pointer.
- **Public provenance hygiene**:
  - Replaced all remaining internal repository locator paths with public URLs or canonical textual locators across `core-v0.1.json`, `chronology-v0.1.json`, and `schema-chronology-v0.1.json`; normalized `deprecated.ruling_ref` to semantic public ruling IDs (`ruling:i6c-2026-11`, `ruling:fix-round1-2026-11`, `ruling:fix-round2-2026-11`, `ruling:fix-round3-2026-12`).

### Texts & Terminology (`data/texts-v0.1.json`)
- **Earliest textual attestation (`first_seen_in`)**: Populated **4,967 / 5,030** Buddhist terms (98.7%) with earliest Taishō attestation work IDs derived from CBETA XML P5 full-text search (`evidence_kind: "editorial_inference"`, source `S-CBETA-FULLTEXT`; 47 ambiguous/compound-boundary items and 16 modern/post-Taishō terms conservatively kept `null`).
- **Creator resolution & date fixes**: Resolved 16 IAST-only BDRC translator references (`person_ref=null` reduced 175 → 160 after also unlinking the apocryphal Cao-Wei colophon on `X02n0205`); fixed `T09n0268`, `T09n0269`, `T24n1490` dynasty normalization (`宋` → `劉宋`); fixed action-verb token adhesion on `T16n0664` (`寶貴`, role `合`) and `T20n1113A` (`指空`, role `校`).
- Totals unchanged: **16,017** works, **3,442** cross-canon parallels, **5,030** terms (**690** with Tibetan Wylie, of which **628** carry `S-DILA-MVP` CC BY-NC-SA 4.0).

### History & Transmission Events (`data/history-v0.1.json`)
- **Events expansion & adversarial review closure**: Expanded `history_events` from **46 → 8,945** (curated **46** + historiography-evidenced `E-HS-*` **20** from *Gaoseng Zhuan* / *Xu Gaoseng Zhuan* / *Song Gaoseng Zhuan* + colophon-derived `E-TL-*`/`E-TF-*` **8,879**) and `assertions` from **2,179 → 11,077**.
- Resolved all major/structural findings from the full adversarial review of colophon-derived events: 5 `major` homonym misattributions (F01/F02) eliminated; 58 over-excluded multi-period works (F07) recovered via conservative `date=null` fallback or disambiguated single-period derivation; 2 `會譯` compilations (F08) reclassified to `textual_formation`; 120 BDRC non-Wylie claims (F09) explicitly annotate BDRC person IDs; all `active_period` display strings (F11) clarified as period-based ranges (`据题署者所属时期`).
- **Lineage fixes (`relations`: 1,861 → 1,860)**: Repointed 23 lineage relations across `景德傳燈錄` cross-master group headings (`P-2668` Yifu → `P-4377` Dayin, `P-2706` Chuji → `P-4378` Yizhou Wuxiang → `P-4379` Jingzhong Shenhui ≠ Heze Shenhui `P-SHENHUI`) and biographical homonym splits; retracted 1 mis-extracted relation (`R-LIN-0054`).

### Open-Data Packaging & Validation
- Restored `LICENSE` to verbatim CC BY 4.0 text for clean SPDX/GitHub license detection; moved the field-level DILA `CC BY-NC-SA 4.0` notice and third-party attributions to dedicated `NOTICE` (cross-referenced in `README.md` and `README.en.md`).
- Added `SHA256SUMS.txt`, `CITATION.cff`, `datapackage.json`, self-contained `scripts/validate.py`, and GitHub Actions CI (`.github/workflows/validate.yml`).

---

## v0.2 — 2026-11-07

- Core identity deduplication (89 duplicate pairs absorbed, `deprecated` 67 → 160); added `periods-v0.1.json` (90 regional periods) and `person.active_period` (1,248 persons) in `schema-core-v0.1.json`.
- Texts Tibetan Wylie enrichment: 62 → 690 non-empty entries (including 628 DILA Mahāvyutpatti `S-DILA-MVP` entries under CC BY-NC-SA 4.0) and Liu-Song / Zhao-Song date fixes.
- History relation/assertion backfills (1,863 → 1,861 relations; 2,181 → 2,179 assertions).
- Documented CC BY-NC-SA 4.0 licensing exception for the `S-DILA-MVP` Tibetan Wylie subset.

---

## v0.1 — 2026-11-03

- Initial public snapshot: Core, Texts, History, Chronology, Atlas backbone & sample packages + 5 Draft 2020-12 JSON Schemas.
