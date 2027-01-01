# EU5VH-TEC-ISSUE-REGISTER-001

- **Document ID:** EU5VH-TEC-ISSUE-REGISTER-001
- **Version:** 0.2
- **Status:** DRAFT — OPEN ITEMS RECORDED
- **Commission:** EU5VH-COMMISSION-ORA-CORRECTION-001 v0.1
- **Workstream:** A — Technical Readiness
- **Initial repository baseline:** `edc8de61c1ee2120871a1442aed48a4c84aa814e`
- **Correction-pass commits:** `1e8356ab131dca6093d71f717788dbf6316ba1df`, `343ca5ad17016dec82dac78ce31edb17b4a65c1b` (subsequent documentation commits may advance branch HEAD)

## 1. Issue register

| Issue ID | Severity | Criterion | Finding | Evidence | Current disposition | Owner |
|---|---|---|---|---|---|---|
| TEC-I-001 | MAJOR | TEC-02 | Reproducible file-level source inventory procedure was absent from original draft | TEC-02 v0.2 Git commands and file-level classifications | File-level procedure specified; execution evidence still required | Project Owner |
| TEC-I-005 | MAJOR | TEC-02 | No existing tool extracts and compares key inventories across arbitrary source commits and target localization snapshots | Existing `tests/scan_grammar_evidence_v0_1.py` is manifest-pinned and scans the working-tree source root; it does not implement arbitrary-tree key comparison | OPEN — key-level work blocked pending separate Commission for read-only tooling and tests | Project Owner |
| TEC-I-006 | MAJOR | TEC-04 | Exact SHA for the original report's claimed post-documentation test rerun was not recorded | Original TEC-04 v0.1 and PR #18 body | OPEN — historical rerun is not independently verifiable | Project Owner |
| TEC-I-007 | MAJOR | TEC-04 | Current correction-pass tests were not executed in the available repository interaction environment | TEC-04 v0.2; no local shell/repository execution evidence | OPEN — requires execution in a real checkout and exact SHA capture | Project Owner |
| TEC-I-002 | INFORMATIONAL | TEC-04 | Corpus validator reports TOOL_BEHAVIOR_TEST: NOT_RUN | `tests/validate_corpus_v0_2.py`; original report | Separate correction suite reported 53 tests; corpus validator itself does not execute those fixtures | Project Owner |
| TEC-I-003 | INFORMATIONAL | TEC-04 | Original scanner report records 2 unmatched closing brackets | Original scanner result at pinned source baseline | Lexical evidence only; no source edit authorized | Project Owner |
| TEC-I-004 | INFORMATIONAL | TEC-04 | No game/runtime or UI test evidence is available in Workstream A | Original PR #18 scope and TEC-04 v0.2 limitations | OPEN as a runtime evidence limitation; no runtime readiness claim | Project Owner |

## 2. Disposition controls

- This register does not accept residual risk or change ORA dispositions.
- `IMPLEMENTED` means a document or procedure text exists; it does not mean `APPROVED`, `VALIDATED` or `PASSED`.
- File-level procedure specification does not close key-level TEC-02.
- Source or localization edits require separate authorization.
- A test result without an exact tested commit SHA and execution evidence is not a pinned verification result.
- Project Owner retains final disposition authority.

## 3. Required follow-up

1. Obtain a separate Commission before implementing a read-only arbitrary-Git-tree key inventory extractor, source/target comparator, schema validator and regression tests.
2. Execute the existing correction suite, corpus validator and pinned source scanner in a local checkout after the correction-pass documentation commit; record exact HEAD SHA, environment, exit codes and outputs.
3. Keep game/parser-runtime and UI/in-game validation explicitly outside TEC-04 unless separately commissioned and evidenced.
