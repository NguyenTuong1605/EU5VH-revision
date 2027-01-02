# EU5VH-TEC-ISSUE-REGISTER-001

- **Document ID:** EU5VH-TEC-ISSUE-REGISTER-001
- **Version:** 0.3
- **Status:** DRAFT — OPEN ITEMS AND EXECUTION EVIDENCE SYNCHRONIZED
- **Commission:** EU5VH-COMMISSION-ORA-CORRECTION-001 v0.1
- **Workstream:** A — Technical Readiness
- **Initial repository baseline:** `edc8de61c1ee2120871a1442aed48a4c84aa814e`
- **Execution Verification SHA:** `81cf1c005be87372d7b39770c54dc9d650b5ad69`

## 1. Issue register

| Issue ID | Severity | Criterion | Finding | Evidence | Current disposition | Owner |
|---|---|---|---|---|---|---|
| TEC-I-001 | MAJOR | TEC-02 | Reproducible file-level source inventory procedure was absent from original draft | TEC-02 v0.3 Git commands and file-level classifications | Procedure specified; its old/new/target inventory commands and report-schema validation have NOT been executed | Project Owner |
| TEC-I-005 | MAJOR | TEC-02 | No existing tool extracts and compares key inventories across arbitrary source commits and target localization snapshots | Existing `tests/scan_grammar_evidence_v0_1.py` is manifest-pinned and scans the working-tree source root; it does not implement arbitrary-tree key comparison | OPEN — key-level work blocked pending separate Commission for read-only tooling and tests | Project Owner |
| TEC-I-006 | MAJOR | TEC-04 | Exact SHA for the original report's claimed post-documentation test rerun was not recorded | Original TEC-04 v0.1 and PR #18 body | Historical claim remains NOT independently verifiable; later pinned Execution Verification is separately recorded at `81cf1c005be87372d7b39770c54dc9d650b5ad69` | Project Owner |
| TEC-I-007 | MAJOR | TEC-04 | Fresh correction-pass test execution evidence was previously unavailable | TEC-04 v0.3 and nine published PR comments, IDs `8274314962`–`8274318268` | CLOSED — execution evidence published for the three specified commands at exact SHA; closure is limited to this execution-evidence gap | Project Owner |
| TEC-I-002 | INFORMATIONAL | TEC-04 | Corpus validator reports TOOL_BEHAVIOR_TEST: NOT_RUN | Published corpus validator transcript, PR comment `8274314962` | Retained as a test-layer distinction; separate correction suite reports 53/53 PASS | Project Owner |
| TEC-I-003 | INFORMATIONAL | TEC-04 | Pinned scanner reports 2 unmatched closing brackets | Published scanner transcript, PR comments `8274315361`–`8274317956` | Lexical evidence only; no source edit authorized and no runtime failure inferred | Project Owner |
| TEC-I-004 | INFORMATIONAL | TEC-04 | No game/runtime or UI test evidence is available in Workstream A | TEC-04 v0.3 limitations | OPEN as a runtime evidence limitation; no runtime readiness claim | Project Owner |

## 2. Disposition controls

- This register does not accept residual risk or change ORA dispositions.
- `IMPLEMENTED` means a document or procedure text exists; it does not mean `APPROVED`, `VALIDATED` or `PASSED`.
- File-level procedure specification does not close key-level TEC-02.
- The pinned scanner pass does not prove that TEC-02's arbitrary old/new/target file-inventory commands or report-schema validation were executed.
- Source or localization edits require separate authorization.
- A test result without an exact tested commit SHA and execution evidence is not a pinned verification result.
- Project Owner retains final disposition authority.

## 3. Required follow-up

1. Obtain a separate Commission before implementing a read-only arbitrary-Git-tree key inventory extractor, source/target comparator, schema validator and regression tests.
2. Execute TEC-02's specified file-level inventory commands against approved immutable old-source, new-source and target snapshots; validate a concrete report instance against the documented schema.
3. Keep game/parser-runtime and UI/in-game validation explicitly outside TEC-04 unless separately commissioned and evidenced.
4. Check and record GitHub CI status/workflow evidence separately; do not infer CI success from local command execution.
