# EU5VH — Initial Term Register

**Status:** DRAFT 0.3  
**Approval:** The `Nation` / `historical_homeland` sense is Approved within its recorded scope; all other entries remain at their listed statuses.  
**Source baseline:** 1.4.10, pending direct key-level evidence.

This register records provisional translations only. Definitions and contextual rules must be expanded after inspection of the relevant source keys and game mechanics.

## Political and government

| Nation (historical / political prose) | Đất nước | Approved | Chỉ dùng khi Nation chỉ cộng đồng chính trị, lịch sử và lãnh thổ/quê hương chung; không dùng máy móc cho cơ chế Country/Nation hoặc nghĩa sắc tộc (Dân tộc). Xem `TERM_DECISION_REGISTER.md`. |
| English term | Vietnamese proposal | Status | Note |
|---|---|---|---|
| Country | Quốc gia | Draft | Keep distinct from State. |
| State | — | Pending Review | No standalone State game concept was identified; “State” appears descriptively in the Integration explanation. Do not standardize as “Nhà nước” yet. |
| Monarch | Quân vương | Draft | Person holding monarchical office; distinguish from Monarchy. |
| Monarchy | Chế độ quân chủ | Draft | Form of government. |
| Ruler | Người cai trị | Draft | Verify titles and character-specific contexts. |
| Legitimacy | Chính danh | Draft | Verify exact game mechanic and tooltip usage. |

## Indices and society

| English term | Vietnamese proposal | Status | Note |
|---|---|---|---|
| Prestige | Uy tín | Draft | Verify whether the mechanic is personal, national, or diplomatic in each context. |
| Stability | Ổn định | Draft | May appear as a score, modifier, or state; adapt grammar without changing the term. |
| Estate | Đẳng cấp | Draft | Social-political estate, not property/real estate. |
| Nobility | Quý tộc | Draft | Estate/group context. |
| Clergy | Tăng lữ | Draft | Estate/group context. |
| Burghers | Thị dân | Draft | Estate/group context. |
| Commoners | Chưa chốt | Pending Review | The Peasants Estate is labeled “Commoners” in the current source; translation requires a separate decision. |
| Peasants (Pop Type) | Nông dân | Draft | Pop type in pops_l_english.yml; do not confuse with the Peasants Estate, whose displayed name is Commoners. |
| Pops | Nhóm dân cư | Draft | A Pop is a group of people sharing pop type, religion, and culture; distinguish from total Population. |
| Population | Dân số | Draft | Population quantity or demographic concept. |

## Diplomacy

| English term | Vietnamese proposal | Status | Note |
|---|---|---|---|
| Subject | Quốc gia phụ thuộc | Draft | Umbrella concept: any Country subordinate to an Overlord. “Chư hầu” may be too narrow as a universal rendering. |
| Vassal | — | Pending Review | No first-class Vassal concept was established in the inspected game-concept file; do not use as a synonym for Subject by default. |
| Tributary | — | Pending Review | No first-class Tributary concept was established in the inspected game-concept file; verify actual subject-type occurrences before proposing a canonical rendering. |
| Personal Union | Liên minh cá nhân | Pending Review | Concept label is present, but detailed mechanic and succession context have not yet been inspected. |
| Annexation | Sáp nhập | Draft | Distinguish from Integration where the mechanics differ. |
| Integration | Hợp nhất | Draft | Administrative incorporation of a conquered Location into its owner's apparatus; explicitly distinct from Annexation. Review Vietnamese wording before approval. |

## Military

| English term | Vietnamese proposal | Status | Note |
|---|---|---|---|
| Levy | Quân trưng tập | Draft | A military unit raised by a Pop when called; Army Levy and Navy Levy are distinct forms. |
| Standing Army | Quân thường trực | Pending Review | Appears descriptively in the Manpower explanation; inspect exact usage and distinguish from regular regiments. |

## Geography and administration

| English term | Vietnamese proposal | Status | Note |
|---|---|---|---|
| Location | Địa điểm | Draft | Verify whether this is a map location or a broader game entity. |
| Province | Tỉnh | Draft | Verify hierarchy and game-specific meaning before final approval. |
| Area | Khu vực | Draft | Keep distinct from Region. |
| Region | Vùng | Draft | Verify administrative/geographical hierarchy. |

## Context-sensitive review queue

The following terms must not be treated as standardized translations until their source contexts and mechanics have been inspected:

- Subject
- Opinion
- Authority
- Control
- Proximity
- Industry
- Regiment
- Faith
- Power
- Core

See [GLOSSARY_REVIEW_QUEUE.md](GLOSSARY_REVIEW_QUEUE.md).

## Interpretation rules

1. Similar English words are not presumed to represent the same game concept.
2. Similar Vietnamese renderings do not justify merging distinct English terms.
3. A contextual variant requires an explicit condition and supporting source keys.
4. Plural forms do not automatically require separate term records.
5. Names, titles, dynasties, and place names require dedicated naming rules.
