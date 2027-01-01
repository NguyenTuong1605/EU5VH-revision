# EU5VH-TEC-ISSUE-REGISTER-001

- **Document ID:** EU5VH-TEC-ISSUE-REGISTER-001
- **Version:** 0.1
- **Status:** DRAFT
- **Commission:** EU5VH-COMMISSION-ORA-CORRECTION-001 v0.1
- **Workstream:** A — Technical Readiness
- **Repository baseline:** `edc8de61c1ee2120871a1442aed48a4c84aa814e`

## 1. Issues

| Issue ID | Severity | Criterion | Finding | Evidence | Current disposition | Owner |
|---|---|---|---|---|---|---|
| TEC-I-001 | MAJOR | TEC-02 | No existing end-to-end source migration/key-drift procedure was found | `EU5VH-COMMISSION-ORA-CORRECTION-001`, manifest, scanner | Procedure drafted; requires Project Owner review | Project Owner |
| TEC-I-002 | INFORMATIONAL | TEC-04 | Corpus validator reports TOOL_BEHAVIOR_TEST: NOT_RUN | `tests/validate_corpus_v0_2.py`, `tests/correction_pass_negative_results.json` | Separate 53-test correction suite was freshly run | Project Owner |
| TEC-I-003 | INFORMATIONAL | TEC-04 | Scanner reports 2 unmatched closing brackets | Fresh scanner result at repository baseline | Lexical evidence only; no source edit authorized | Project Owner |
| TEC-I-004 | INFORMATIONAL | TEC-04 | No game/runtime or UI test available in executed Workstream A scope | Issue 17 execution scope | Limitation recorded; not converted to PASS for game readiness | Project Owner |

## 2. Disposition controls

- This register does not accept residual risk or change ORA dispositions.
- `IMPLEMENTED` means the procedure/report exists; it does not mean `APPROVED`, `VALIDATED` or `PASSED`.
- Source or localization edits require separate authorization.
- Project Owner retains final disposition authority.
