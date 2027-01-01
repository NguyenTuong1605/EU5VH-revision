# EU5VH — Batch 2b Manifest v0.3

- **Status:** DRAFT — contextual triage complete; correction proposal and translation pending
- **Batch:** 2b — Terminology Propagation & Correction
- **Repository:** NguyenTuong1605/EU5VH-revision
- **Base branch:** `main`
- **Working branch:** `docs/batch-02b-manifest`
- **Snapshot commit scanned:** `c96ae808d8711bd4d0dda43d3566bc157484ae93`
- **Scope approval:** Project Owner approved Batch 2b scope on 2027-01-01.
- **Execution status:** Discovery and contextual adjudication artifacts only. No localization values modified. No files in `source/` or `main` modified. No PR opened or merged.

## 1. Authority and boundary

The approved terminology baseline is `documentation/localization/APPROVED_TERMS.md`. This manifest records evidence and proposed actions; it does not mark any translation Approved and does not itself authorize changes beyond the already approved Batch 2b scope.

Automated lexical matches are candidates only. Contextual adjudication separates untranslated text, partial terminology, proper names, and lexical false positives.

## 2. Verified seed inventory

The following entries were checked directly in the source and target versions of `game_concepts_l_english.yml`.

| File | Key | Source value | Current target value | Issue classification | Proposed action | Status |
|---|---|---|---|---|---|---|
| game_concepts_l_english.yml | `game_concept_union` | `Union` | `Liên hiệp` | Historical report discrepancy; current value aligns with approved Union terminology | No correction currently indicated; reconcile stale Batch 1 report | Review |
| game_concepts_l_english.yml | `game_concept_control` | `Control` | `Kiểm soát` | Historical report discrepancy; current value aligns with approved Control terminology | No correction currently indicated; reconcile stale Batch 1 report | Review |
| game_concepts_l_english.yml | `game_concept_owned` | `Owned` | `Thuộc sở hữu` | Morphology / sentence-composition risk | Review concept label and every linked sentence context; propose a context-safe form without changing link identifiers | Draft |
| game_concepts_l_english.yml | `game_concept_controlled` | `Controlled` | `Được kiểm soát` | Morphology / sentence-composition risk | Review concept label and every linked sentence context; propose a context-safe form without changing link identifiers | Draft |
| game_concepts_l_english.yml | `game_concept_core` | `Core` | `Cốt lõi` | Terminology consistency candidate | Review against occurrences such as “Vùng trung tâm”, “vùng lõi” and the previously reported “Vùng cốt lõi”; determine whether these are the same game concept before proposing changes | Draft |

## 3. Repository-wide discovery

The supplied snapshot was scanned in full:

| Check | Result |
|---|---:|
| Source localization files | 584 |
| Target localization files | 584 |
| Matched relative file paths | 584 / 584 |
| Source-only / target-only files | 0 / 0 |
| Parsed source keys | 242,683 |
| Parsed target keys | 242,683 |
| Source keys missing in target | 0 |
| Target-only keys | 0 |
| Duplicate parsed keys | 0 |
| Exact source/target value matches | 130,102 |
| Keys with approved English terms in source prose | 10,442 |
| Initial target prose candidate rows | 1,348 |

The scan used the observed one-line `KEY: "Value"` form and 32 approved English terms. It excluded bracketed scopes/placeholders, dollar-delimited variables, and icon tokens from the target prose scan. The result is a lexical screen, not a complete Paradox parser.

## 4. Contextual adjudication — complete at triage level

All 1,348 candidate rows were checked against the actual source and target files:
- 1,348/1,348 keys found in both source and target.
- 1,348/1,348 source values matched the candidate inventory.
- 1,348/1,348 target values matched the candidate inventory.
- Source and target line numbers were resolved independently.

| Adjudication | Keys | Status |
|---|---:|---|
| Untranslated prose — high confidence | 918 | Actionable candidate |
| Untranslated UI/title — high confidence | 360 | Actionable candidate |
| Partially translated approved term | 64 | Actionable candidate |
| Possible proper name | 3 | Pending identity verification |
| Lexical false positive — proper name | 3 | Excluded |
| **Total** | **1,348** | |

**Current actionable correction candidate set: 1,342 keys.** This is not an approved translation list. No localization values have been edited.

Detailed decision record: `documentation/localization/BATCH_02B_CONTEXTUAL_ADJUDICATION.md`.

## 5. Partial-term findings

The 64 partial-translation rows occur across 21 files. Matched-term row counts:

| Term | Rows |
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

Apply `APPROVED_TERMS.md` in context; do not perform blind string replacement. The three proper-name false positives are Union Springs and the poet Ausiàs March. Three additional short values (MAC, MAC_ADJ, and character name March) remain Pending identity verification.

## 6. Required implementation controls

Before localization edits:
1. Group the 1,342 actionable rows into bounded batches by file and semantic domain.
2. Translate complete English prose and UI/title strings, not just the matched glossary word.
3. Apply approved terminology while preserving historical meaning and Vietnamese grammar.
4. Preserve keys, scopes, variables, placeholders, formatting tags, icons, escape sequences, and newline tokens exactly.
5. Run structural and token-integrity comparisons against the source and the pre-edit target.
6. Keep linguistic review and technical validation as separate statuses.
7. Keep the three possible proper names out of the correction set until identity is confirmed.

## 7. Technical constraints

- Do not modify `source/`.
- Do not modify `main`.
- Preserve localization keys exactly.
- Source uses the observed `KEY: "Value"` form; do not mechanically add legacy `:0` markers.
- No translation in this manifest is marked Approved.
- No technical validation of proposed edits has been performed because no localization edits have been made.

## 8. Current result and next step

Repository-wide lexical discovery and contextual triage are complete for the supplied snapshot. The next controlled operation is to prepare a file-grouped correction proposal for the 1,342 actionable keys, then implement in bounded batches with token-preservation checks and separate linguistic/technical review.

**Manifest v0.3 remains DRAFT.** It does not authorize an edit pass, create a PR, or change the state of any prior translation decision.
