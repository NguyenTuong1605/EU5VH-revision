# EU5VH — Batch 2b Manifest v0.1

- **Status:** DRAFT — inventory baseline; not a translation approval
- **Batch:** 2b — Terminology Propagation & Correction
- **Repository:** NguyenTuong1605/EU5VH-revision
- **Base branch:** `main`
- **Working branch:** `docs/batch-02b-manifest`
- **Source baseline:** `source/game_concepts_l_english.yml` at blob `3a70baf3df7478778109d32268a9ede9b000d232`
- **Target baseline:** `Europa Universalis V Viet hoa/game_concepts_l_english.yml` at blob `5070e2a60a8ccf6865200d759d167de6bc46b6eb`
- **Scope approval:** Project Owner approved Batch 2b scope on 2027-01-01.
- **Execution status:** No localization values modified. No files in `source/` or `main` modified. No PR opened or merged.

## 1. Purpose

Create a traceable candidate inventory for Batch 2b. This manifest does not authorize bulk translation beyond the approved Batch 2b scope, does not convert Draft translations into Approved decisions, and does not claim exhaustive repository-wide coverage.

The approved terminology baseline is `documentation/localization/APPROVED_TERMS.md`. Existing batch reports are treated as historical evidence and must be reconciled against the current file contents before any edit.

## 2. Verified candidate inventory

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

## 5. Required expansion before implementation

The five rows above are a **verified seed inventory**, not the complete Batch 2b manifest. Before translation or correction begins, expand the manifest by scanning all 584 localization files in both source and target for:

1. Exact glossary terms and inflections, including lower-case forms in prose.
2. Localization keys that reference the approved concepts.
3. Variants and compounds related to core / owned / controlled.
4. Existing translations that are still English or conflict with approved terminology.
5. Linked text whose grammar depends on concept labels such as `owned` and `controlled`.

For each added row, record the exact source and target values, file path, key, issue evidence, proposed action and status. Preserve all key names and game tokens.

## 6. Technical constraints

- Do not modify `source/`.
- Do not modify `main`.
- Preserve localization keys exactly.
- Preserve every scope, variable, placeholder, formatting tag, icon, escape sequence and newline token according to the actual EU5 v1.4.10 grammar evidence and approved Technical Integrity Corpus.
- The source uses the observed `KEY: "Value"` form; do not mechanically add legacy `:0` version markers.
- Linguistic approval and technical validation remain separate results.
- No translation in this manifest is marked Approved.

## 7. Exit criteria for the manifest

The manifest can be submitted for implementation only after:
- The full candidate set within Batch 2b's approved scope has been enumerated.
- Historical report discrepancies have been reconciled or explicitly recorded as unresolved.
- Every candidate has source/target evidence and an unambiguous proposed action.
- Out-of-scope keys have been excluded with a reason.
- The Project Owner has reviewed any new terminology decision required by the findings.

## 8. Current result

**Manifest v0.1 is a verified seed inventory only.** It establishes five checked concept keys and identifies two stale-report discrepancies. It is not yet an exhaustive key list and does not authorize the translation/editing phase. The next operation is repository-wide candidate discovery and manifest expansion.
