# buddhism-data — 显密文库佛教数据库（公开发布快照）

**语言 / Language**：简体中文 | [English](README.en.md)

[显密文库](https://www.xianmi.co/buddhism/)佛教文献与传播时空数据库的公开数据仓：发布**版本化 JSON 数据快照**、Draft 2020-12 JSON Schema、校验和与许可元信息，供佛学研究、学术引用与社区协作。在线浏览、时空地图、立体地形、历史长河视图与分片下载见站点 [`www.xianmi.co/buddhism/`](https://www.xianmi.co/buddhism/)；本仓负责版本化快照、完整整包归档与协作入口。

## 数据包（`data/`）

| 文件 | 内容 | 规模（v0.3.0 快照） |
| --- | --- | --- |
| `core-v0.1.json` | 共享内核：人物 / 地点 / 来源统一注册表 | 4,443 人（有效 4,258 · deprecated 185 · `active_period` 1,272）· 162 地 · 304 来源 |
| `texts-v0.1.json` | 五藏经目（大正藏 / 卍续藏 / 巴利三藏 / 德格甘珠尔 / 德格丹珠尔）+ 跨藏平行对照 + 佛典术语 | 16,017 部 · 3,442 对照 · 5,030 术语（`first_seen_in` 4,967 · 藏语 Wylie 690，其中 `S-DILA-MVP` 628，许可见下） |
| `history-v0.1.json` | 宗派传统、师承法脉与传播事件 | 96 传统 · 8,945 事件（精编 46 + 史料取证 `E-HS-*` 20 + 题署推导 `E-TL-*`/`E-TF-*` 8,879）· 1,860 关系 · 11,077 断言 |
| `chronology-v0.1.json` | 纪年基座：中国年号 / 佛历换算 / 藏历绕迥 | 1,315 年号 + 3 佛历规则 + 2 绕迥规则 |
| `periods-v0.1.json` | 区域历史时期参照表（人物 `active_period` 与事件时段共用基座） | 91 时期 |
| `backbone-v0.2.json` | 传播事件主干（Atlas Profile） | 68 作品 · 72 文本版本 · 6 实物 · 100 事件 · 73 案例 |
| `samples-v0.1.json` / `samples-texts-v0.1.json` | Atlas / Texts Profile 手写样例（Schema 演示） | 12 案例 · 5 部样例 |
| `schema-*.json` | 全套 JSON Schema（Draft 2020-12）：`core` / `texts` / `history` / `chronology` / `periods` / `atlas` | 6 份 |

> **与站点下载的对应关系**：因边缘静态资产单文件 ≤ 25 MiB 限制，站点 `/buddhism/` 将 `texts-v0.1.json`（约 26 MB）按五藏经目、平行对照、术语拆为 7 个分片与 `texts-v0.1.index.json`；本仓直接提供未拆分权威整包与 `SHA256SUMS.txt`，二者记录集合严格同构。

## 数据纪律与使用须知

- **来源断言与证据分层**：每条公开事实字段均带来源断言（`source_ids` / `assertion_ids` 溯源：引文、URL、定位、访问日期）；`traditional_account`（传统记载）、`catalogue_metadata`（经目题署）、`modern_scholarship`（现代研究）、`editorial_inference`（编辑推断）等证据等级分标，传统叙事不冒充同期史料。
- **不猜值**：未知日期与坐标保持 `null`，不为展示虚构数值；公元纪年没有 0 年。
- **事件分层口径**：`history-v0.1.json` 含三层事件——精编主干 46 条、高僧传原典直证 `E-HS-*` 20 条，以及由经目题署机械推导的翻译/撰述事件 `E-TL-*`/`E-TF-*` 8,879 条（其中 5,533 条因题署无纪年依据或跨朝分歧而保守留 `date: null`，可按 ID 前缀过滤）。
- **术语首出（`first_seen_in`）与活动时期（`active_period`）**：`first_seen_in`（4,967 条）基于 CBETA XML P5 大正藏全文检索生成（`editorial_inference`），反映大正藏最早字面出现部号而非历史概念起源年；`active_period` 附 `derivation` 推断方法与依据，反映人物所属历史时期段而非个人精确生卒。
- **废弃实体（tombstone）**：合并吸收或清洗的旧实体保留 `deprecated` 标注（只增不删，不回收编号），其中 `reason: "absorbed"` 带 `absorbed_by` 指向最终幸存实体；下游分析请过滤或重定向。
- **草稿深度限定**：`source_checked` 为内部编辑抽检口径，未经外部佛教学者同行评议；引用时请保留此限定。
- **外部来源许可**：引用的外部来源内容遵循各自条款（Wikidata / SuttaCentral / BDRC 目录为 CC0；CBETA 按其站点条款；版权工具书仅存事实核对定位，不复制正文）。

## 校验与复现

本仓附带离线自检脚本（需 Python 3.10+ 与 `jsonschema>=4.19`），可一次性验证 `SHA256SUMS.txt`、全部 8 个数据包与 6 份 Draft 2020-12 Schema、跨包无废弃引用及 DILA 藏语子集完整性：

```bash
python3 scripts/validate.py
```

## 许可与引用

本仓总体以 **CC BY 4.0** 释出（见完整法条 [LICENSE](LICENSE)）：可自由引用、再分发与衍生（含商业用途），须署名并注明快照版本。标准学术引用元数据见 [CITATION.cff](CITATION.cff)（GitHub 页右侧支持一键复制引用），建议署名：

> 显密文库佛教数据库（xianmi.co/buddhism），buddhism-data 快照 v0.3.0

引用藏语 Wylie 子集（`S-DILA-MVP`）时，**必须同时遵守**下方例外小节与 [NOTICE](NOTICE) 中的署名及许可义务。

### 例外：藏语 Wylie 子集（CC BY-NC-SA 4.0）

> 本数据库总体遵循 CC BY 4.0，其中 `texts-v0.1.json` terms 段标有 `S-DILA-MVP` 来源之 `tibetan_wylie` 藏语字段继承 **CC BY-NC-SA 4.0** 许可协议分标（完整声明见 [NOTICE](NOTICE)）。

该子集（v0.3.0 快照为 628 条，按 `provenance.source_ids` 含 `S-DILA-MVP` 机器可过滤）的藏语 Wylie 转写采自**法鼓文理学院（Dharma Drum Institute of Liberal Arts, DILA）佛学规范数据库**所收录之《翻译名义大集》（Mahāvyutpatti）TEI 数字化版本：

- **许可**：CC BY-NC-SA 4.0（知识共享「署名-非商业性使用-相同方式共享 4.0 国际」；9 世纪梵藏汉古典底本属公有领域）。再分发该子集或含其衍生的数据库、以及商业性使用，须遵守 NC（非商业性）与 SA（相同方式共享）条款。
- **署名（中文）**：藏语术语（Wylie）对照数据采自法鼓文理学院佛学规范数据库所收录之《翻译名义大集》（Mahāvyutpatti）TEI 数字化版本，依 CC BY-NC-SA 4.0 许可协议再利用。感谢法鼓文理学院（DILA）之数字化贡献。
- **署名（英文）**：Tibetan Wylie terminology equivalents in `texts-v0.1.json` are sourced from the Mahāvyutpatti TEI P5 digital edition published by the Dharma Drum Institute of Liberal Arts (DILA) Buddhist Authority Database (<https://glossaries.dila.edu.tw/>), licensed under CC BY-NC-SA 4.0. We gratefully acknowledge DILA's contribution to Buddhist digital humanities.

## 版本记录

完整变更日志见 [CHANGELOG.md](CHANGELOG.md)：

- **v0.3.0（2026-12-29）**：完成 12+ 组同名异人全量拆分与法脉纠偏（新发 29 消歧实体、吸收 `P-0133`→`P-B10`、净众神会与荷泽神会解耦、24 对二轮合并与 15 名 IAST 译师补全）；术语 `first_seen_in` 落地 4,967 条；`history_events` 扩至 8,945 条并完成全量对抗复核发现的 F01–F11 收口；新增 `schema-periods-v0.1.json` 与 `PERIOD-CN-WUYUE`；补齐 `NOTICE`、`CITATION.cff`、`datapackage.json`、`SHA256SUMS.txt` 与离线校验 CI。
- **v0.2（2026-11-07）**：Core 身份合并收口（89 对吸收）、藏语 Wylie 增至 690 条并落地 DILA NC-SA 许可分标、新增 `periods-v0.1.json` 与 `person.active_period`。
- **v0.1（2026-11-03）**：首发快照（Core / Texts / History / Chronology 四包 + 5 份 Schema + backbone / samples）。

## English Summary

**buddhism-data** publishes versioned JSON data snapshots, Draft 2020-12 JSON Schemas, checksums, and citation metadata for the [Xianmi Library Buddhist Texts & Transmission Atlas](https://www.xianmi.co/buddhism/) ([English Overview](https://www.xianmi.co/en/)). Snapshot `v0.3.0` covers 4,443 persons (4,258 active, 185 tombstoned), 162 places, 304 bibliographic sources, 16,017 canon entries across five canons (Taishō, Manji Xuzang, Pāli Tipiṭaka, Derge Kangyur, Derge Tengyur), 3,442 cross-canon parallels, 5,030 multilingual terms (4,967 with CBETA earliest textual attestations), 96 traditions, 8,945 events, 1,860 relations, 1,315 Chinese reign eras, and 91 regional historical periods. Licensed overall under [CC BY 4.0](LICENSE), with the 628-entry DILA Tibetan Wylie terminology subset (`S-DILA-MVP`) licensed under CC BY-NC-SA 4.0 (see [NOTICE](NOTICE)). Full English documentation: [README.en.md](README.en.md).
