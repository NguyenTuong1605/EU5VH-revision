# EU5VH — Batch 2b Contextual Adjudication Report v0.1

- **Status:** DRAFT — contextual triage completed; translation and technical validation not authorized by this report
- **Repository snapshot:** `docs/batch-02b-manifest`
- **Snapshot commit scanned:** `c96ae808d8711bd4d0dda43d3566bc157484ae93`
- **Candidate source:** `BATCH_02B_PLAIN_TEXT_CANDIDATES.csv` (1,348 rows)
- **Scope:** candidate rows generated from all 584 source/target localization file pairs
- **Date:** 2027-01-01

## 1. Validation of candidate evidence

All 1,348 candidate rows were re-opened against the supplied snapshot's actual source and target files.

- 1,348/1,348 keys were found in both source and target files.
- 1,348/1,348 source values exactly matched the candidate CSV.
- 1,348/1,348 target values exactly matched the candidate CSV.
- Source and target line numbers were independently resolved and recorded.
- No candidate was edited during adjudication.

This confirms the candidate CSV is aligned with the supplied snapshot for the selected keys. It does not validate the complete YAML grammar or game runtime behavior.

## 2. Adjudication result

| Classification | Keys | Decision |
|---|---:|---|
| Untranslated prose — high confidence | 918 | Source and target values are identical English narrative/descriptive text. Translate the complete value. |
| Untranslated UI/title — high confidence | 360 | Source and target values are identical English labels, tooltips, titles, modifiers, or UI strings. Translate the user-facing text. |
| Partially translated approved term | 64 | Vietnamese text exists, but at least one approved glossary term remains in English. Apply the approved term in context. |
| Possible proper name | 3 | Keep Pending; verify canonical identity before any change. |
| Lexical false positive — proper name | 3 | Exclude from glossary correction; preserve the proper name. |
| **Total** | **1,348** | |

The 918 prose rows and 360 UI/title rows were exact source/target matches. These 1,278 rows are strong evidence of untranslated content, not merely a keyword match. The 64 partial-translation rows were reviewed individually for whether the matched term functions as a game concept. Three proper-name false positives were excluded.

## 3. Partial-translation review

The 64 actionable partial-translation rows occur across 21 files. Term hit counts:

| Approved term | Rows |
|---|---:|
| Appanage | 21 |
| Pops | 19 |
| Overlord | 6 |
| Dominion | 3 |
| March | 3 |
| Ruler | 3 |
| Liberty Desire | 2 |
| Country | 2 |
| Control | 1 |
| Diplomacy | 1 |
| Great Power | 1 |
| Location | 1 |
| Subject | 1 |

These are row counts by matched term. The proposed Vietnamese equivalents must follow `APPROVED_TERMS.md`, including context-sensitive grammar. Examples include Appanage → Phong địa, Pops → Nhóm dân cư, Overlord → Tông chủ, Dominion → Lãnh thổ tự trị, March → Phiên trấn, Liberty Desire → Khát vọng tự chủ, and Great Power → Cường quốc.

The term match is not a license to replace every occurrence mechanically. Inflection, syntactic role, and sentence meaning still require review when preparing the actual translation patch.

## 4. Exclusions and pending identity checks

### Lexical false positives — exclude

- `credits_l_english.yml / ROLE_RECORDED_IROQUOIS`: “Union Springs” is a place name in New York, not the diplomacy concept Union.
- `events/DHE/flavor_ara_l_english.yml / flavor_ara.10.historical_info`: Ausiàs March is the proper name of a Valencian poet.
- `advances_l_english.yml / ara_valencian_golden_age_desc`: “Ausiàs March” is a proper name in the translated passage.

### Possible proper names — Pending

- `country_names_l_english.yml / MAC`
- `country_names_l_english.yml / MAC_ADJ`
- `character_names_l_english.yml / March`

These three short values require canonical identity confirmation. They are not included in the actionable correction set.

## 5. Files produced

The full adjudication inventory records exact file path, source line, target line, key, source value, target value, matched term, classification, confidence, evidence, recommended action, and separate linguistic/technical statuses.

The inventory is split into files for practical review:
- `BATCH_02B_ADJUDICATION_PROSE_PART_01.csv`
- `BATCH_02B_ADJUDICATION_PROSE_PART_02.csv`
- `BATCH_02B_ADJUDICATION_UI.csv`
- `BATCH_02B_ADJUDICATION_PARTIAL_TERMS.csv`
- `BATCH_02B_ADJUDICATION_NAME_EXCLUSIONS.csv`

## 6. Decision and boundary

Contextual adjudication of the 1,348 lexical candidates is complete at the triage level:

- **1,342 rows** are actionable translation/correction candidates (918 untranslated prose, 360 untranslated UI/title, 64 partially translated approved terms).
- **3 rows** are excluded lexical false positives.
- **3 rows** remain Pending identity verification.

This is a correction candidate set, not a translation approval. No localization values were modified. No token-integrity validation has been run on proposed edits because no edits have been made. `source/` and `main` remain untouched. No PR was opened or merged.

## 7. Next controlled step

Prepare a correction proposal from the 1,342 actionable rows, grouped by file and semantic domain. Translate in bounded batches, preserve all game tokens, run structural/token comparisons, and submit the resulting localization changes for separate linguistic and technical review. The three possible proper names must remain excluded until resolved.
