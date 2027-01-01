# EU5VH — Batch 2b Manifest v0.2

- **Status:** DRAFT — repository-wide lexical discovery completed; contextual adjudication pending
- **Batch:** 2b — Terminology Propagation & Correction
- **Repository:** NguyenTuong1605/EU5VH-revision
- **Base branch:** `main`
- **Working branch:** `docs/batch-02b-manifest`
- **Snapshot commit scanned:** `c96ae808d8711bd4d0dda43d3566bc157484ae93`
- **Source baseline:** `source/game_concepts_l_english.yml` at blob `3a70baf3df7478778109d32268a9ede9b000d232`
- **Target baseline:** `Europa Universalis V Viet hoa/game_concepts_l_english.yml` at blob `5070e2a60a8ccf6865200d759d167de6bc46b6eb`
- **Scope approval:** Project Owner approved Batch 2b scope on 2027-01-01.
- **Execution status:** Discovery artifacts only. No localization values modified. No files in `source/` or `main` modified. No PR opened or merged.

## 1. Purpose and authority

Create a traceable candidate inventory for Batch 2b. This manifest does not authorize work outside the approved Batch 2b scope, does not convert Draft translations into Approved decisions, and does not treat automated lexical matches as confirmed defects.

The approved terminology baseline is `documentation/localization/APPROVED_TERMS.md`. Existing batch reports are historical evidence and must be reconciled against current file contents before any edit.

## 2. Verified seed inventory

The following entries were checked directly in the current source and target versions of `game_concepts_l_english.yml`.

| File | Key | Source value | Current target value | Issue classification | Proposed action | Status |
|---|---|---|---|---|---|---|
| game_concepts_l_english.yml | `game_concept_union` | `Union` | `Liên hiệp` | Historical report discrepancy; current value aligns with approved Union terminology | No correction currently indicated; reconcile stale Batch 1 report | Review |
| game_concepts_l_english.yml | `game_concept_control` | `Control` | `Kiểm soát` | Historical report discrepancy; current value aligns with approved Control terminology | No correction currently indicated; reconcile stale Batch 1 report | Review |
| game_concepts_l_english.yml | `game_concept_owned` | `Owned` | `Thuộc sở hữu` | Morphology / sentence-composition risk | Review concept label and every linked sentence context; propose a context-safe form without changing link identifiers | Draft |
| game_concepts_l_english.yml | `game_concept_controlled` | `Controlled` | `Được kiểm soát` | Morphology / sentence-composition risk | Review concept label and every linked sentence context; propose a context-safe form without changing link identifiers | Draft |
| game_concepts_l_english.yml | `game_concept_core` | `Core` | `Cốt lõi` | Terminology consistency candidate | Review against occurrences such as “Vùng trung tâm”, “vùng lõi” and the previously reported “Vùng cốt lõi”; determine whether these are the same game concept before proposing changes | Draft |

## 3. Evidence reconciliation

The current target values for `game_concept_union` and `game_concept_control` do **not** match the problem descriptions in `BATCH_01_REPORT.md` (which recorded “Công đoàn” and “Điều khiển”). The live target file currently contains “Liên hiệp” and “Kiểm soát”, respectively.

Therefore:
- Do not overwrite these two entries based solely on the historical report.
- Treat the report entries as potentially stale or as evidence of an earlier state.
- Confirm their history from Git commits/PR diffs if a historical root cause is needed.
- Their present values should remain unchanged unless further contextual evidence identifies a real defect.

## 4. Approved terminology references

Batch 2b must apply the current approved terminology where semantically appropriate, including:

- Subject → Thuộc quốc
- Overlord → Tông chủ
- Vassal → Chư hầu
- Tributary → Nước triều cống
- March → Phiên trấn
- Appanage → Phong địa
- Fiefdom → Thái ấp
- Dominion → Lãnh thổ tự trị
- Subject Loyalty → Lòng trung thành của thuộc quốc
- Liberty Desire → Khát vọng tự chủ
- Diplomacy → Ngoại giao
- Alliance → Liên minh
- Union → Liên hiệp
- Personal Union → Liên hiệp cá nhân
- Annexation / Annex → Sáp nhập
- Integration / Integrate → Hợp nhất
- Guarantee → Bảo đảm
- Control → Kiểm soát

Full source of truth: `documentation/localization/APPROVED_TERMS.md`.

## 5. Repository-wide discovery — completed at lexical-screening level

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
| Target prose candidate rows retaining an approved English term | 1,348 |

The scan used the observed one-line `KEY: "Value"` form. It searched 32 approved English terms case-insensitively with simple plural suffix handling, after excluding bracketed scopes/placeholders, dollar-delimited variables, and icon tokens from the prose scan.

**Important:** The 1,348 rows are candidate occurrences, not confirmed translation defects. Common words such as *country*, *region*, *march*, *union*, *area*, and *alliance* require semantic review. The scan does not replace a Paradox parser, context review, or token-integrity validation.

Detailed methodology and counts: `documentation/localization/BATCH_02B_DISCOVERY_REPORT.md`.

## 6. Candidate inventory and required contextual adjudication

The lexical scan has established the candidate set at a screening level. Before any localization edit:

1. Review each candidate against its exact key, source value, target value, and surrounding linked text.
2. Exclude ordinary lexical uses, proper names, and valid retained English with an explicit reason.
3. Identify true untranslated terminology, mistranslations, inconsistent approved-term variants, and grammar issues.
4. Review linked concept labels and text composition for `owned`, `controlled`, and `core`.
5. Reconcile the 1,348 candidate rows into a smaller, evidence-backed correction manifest.
6. Record exact proposed Vietnamese values and token-preservation checks for every key selected for editing.
7. Keep terminology approval, linguistic review, and technical validation as separate statuses.

No candidate is authorized for correction solely because the scanner matched an English word.

## 7. Technical constraints

- Do not modify `source/`.
- Do not modify `main`.
- Preserve localization keys exactly.
- Preserve every scope, variable, placeholder, formatting tag, icon, escape sequence, and newline token according to the actual EU5 v1.4.10 grammar evidence and approved Technical Integrity Corpus.
- The source uses the observed `KEY: "Value"` form; do not mechanically add legacy `:0` version markers.
- Linguistic approval and technical validation remain separate results.
- No translation in this manifest is marked Approved.

## 8. Exit criteria

The manifest can be submitted for implementation only after:
- All lexical candidates have been contextually adjudicated or explicitly deferred.
- Historical report discrepancies have been reconciled or explicitly recorded as unresolved.
- Every selected correction has exact source/target evidence and an unambiguous proposed action.
- Out-of-scope keys have been excluded with a reason.
- Token-preservation requirements have been checked for the proposed edits.
- The Project Owner has reviewed any new terminology decision required by the findings.

## 9. Current result

**Manifest v0.2 establishes complete file/key coverage for the supplied snapshot and completes automated lexical discovery.** It does not yet establish the final correction set, authorize translation/editing, or certify technical integrity. The next operation is contextual adjudication of the 1,348 candidate rows and the linked `owned` / `controlled` / `core` review track.
