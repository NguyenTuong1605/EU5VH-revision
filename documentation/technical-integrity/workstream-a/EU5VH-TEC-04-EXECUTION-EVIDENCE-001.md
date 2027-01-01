# EU5VH-TEC-04 — Execution Evidence Record 001

- **Record ID:** EU5VH-TEC-04-EXECUTION-EVIDENCE-001
- **Version:** 0.1
- **Status:** EXECUTED — REPOSITORY-LEVEL COMMANDS PASS; OTHER VERIFICATION LAYERS PENDING / BLOCKED
- **Verification basis:** EU5VH-TEC-VERIFICATION-PLAN-001 v0.2
- **Commission:** EU5VH-COMMISSION-WA-A3-001 v0.1
- **Repository:** NguyenTuong1605/EU5VH-revision
- **Execution date:** 2027-01-01 (as reported by executor)
- **Target commit:** `f63d01396509b0e0a678cbb28c4c616cefa80549`
- **Target tree:** `1cfe851653215bddc4e097b2bc20db82a79f8063`
- **Source commit preflight:** `f00d85d3c54c3f138d0034020319c7b53dc58815`

## 1. Scope and authorization

The Project Owner authorized limited execution of exactly the three repository-level commands in Verification Plan v0.2, pinned to the target commit and tree above.

This record documents executor-reported results. It does not authorize or record changes to source, tests, fixtures, workflows, repository settings, plans, or PR lifecycle. It does not establish TEC-04 acceptance, Workstream A / ORA acceptance, or release readiness.

## 2. Preflight

The executor reported that all preflight checks passed:

| Check | Reported result |
|---|---|
| HEAD equals target commit | PASS |
| HEAD tree equals target tree | PASS |
| Working tree clean before execution | PASS |
| Required source commit exists locally | PASS |
| Requested JSON output path absent before execution | PASS |
| Final HEAD and tree unchanged | PASS |
| Final tracked diff empty / working tree clean | PASS |

Exact values:
- HEAD: `f63d01396509b0e0a678cbb28c4c616cefa80549`
- Tree: `1cfe851653215bddc4e097b2bc20db82a79f8063`
- Source commit: `f00d85d3c54c3f138d0034020319c7b53dc58815`

## 3. Command results

### 3.1 Correction regression suite

Command:

```bash
python3 tests/test_correction_pass.py --json-out /tmp/eu5vh-a3-0001-correction-pass.json
```

- **Disposition:** PASS
- **Exit code:** 0
- **Tests:** 53/53 passed (12 positive, 41 negative)
- **JSON artifact:** `/tmp/eu5vh-a3-0001-correction-pass.json`
- **Reported size:** 47,127 bytes
- **Metadata discrepancy:** The JSON report's embedded `command` field names the script's default output path `tests/correction_pass_negative_results.json`, rather than the actual invocation path under `/tmp`.
- **Actual output path:** The executor reports that the JSON artifact was written to the requested `/tmp` path and that no tracked file at the default path was created.

The metadata discrepancy is retained as a provenance qualification. It does not, by itself, alter the reported exit code or test count. The report and script were not modified during this pass.

### 3.2 Corpus validation

Command:

```bash
python3 tests/validate_corpus_v0_2.py
```

- **Disposition:** PASS
- **Exit code:** 0
- **Fixtures:** 49 total
  - 41 executable-classified
  - 8 evidence-only
- **Tool-behavior tests:** NOT RUN by this validator.

Corpus validation is not tool-behavior verification.

### 3.3 Grammar evidence lexical scan

Command:

```bash
python3 tests/scan_grammar_evidence_v0_1.py
```

- **Disposition:** PASS
- **Exit code:** 0
- **Source files scanned:** 584
- **Entries scanned:** 253,404
- **Lexical findings:** Two unmatched closing-bracket occurrences reported.

This is a lexical evidence scan only. It is not game parser, runtime, or UI verification. The two findings remain recorded; this execution record does not classify them as confirmed game parser errors.

## 4. Evidence artifacts and provenance

The executor reported retaining:

- JSON report: `/tmp/eu5vh-a3-0001-correction-pass.json` (47,127 bytes).
- Combined command transcript: `/tmp/1798805920550-copilot-tool-output-845-a690d99e-be93-4668-93b6-72ecaf463008.txt`.
- Python-generated cache files were removed after execution.

**Evidence availability qualification:** The paths, size, and execution results above are transcribed from the executor's completion report. The artifact bytes and transcript were not independently fetched or hashed while preparing this repository record. SHA-256 values were not supplied; therefore artifact hashes are **NOT RECORDED**, not inferred. The temporary paths are execution-host paths and are not asserted to be repository-tracked artifacts.

## 5. Environment and repository integrity

The executor reports:
- Final HEAD remained `f63d01396509b0e0a678cbb28c4c616cefa80549`.
- Final tree remained `1cfe851653215bddc4e097b2bc20db82a79f8063`.
- Tracked diff was empty and working tree clean.
- No source, tests, fixtures, plans, commits, or PR state were changed by the test execution.

These are executor-reported observations. This documentation commit is a separate subsequent change on the PR branch and does not alter the pinned test target.

## 6. Layered disposition

| Verification layer | Disposition | Boundary |
|---|---|---|
| Correction regression suite | PASS | 53/53 tests at exact target SHA |
| Corpus validation | PASS | 49 fixtures; tool-behavior tests NOT RUN |
| Grammar evidence lexical scan | PASS | Two unmatched closing-bracket lexical findings retained |
| GitHub CI | PENDING / BLOCKED | No new CI evidence established by these commands |
| EU5 parser/runtime | PENDING / BLOCKED | No game parser/runtime execution established |
| UI / in-game rendering | PENDING / BLOCKED | No game UI execution established |
| TEC-04 overall acceptance | NOT ESTABLISHED | Requires separate layer evidence and Project Owner disposition |
| Workstream A / ORA acceptance | NOT ESTABLISHED | Outside this execution record |

A PASS in one repository-level layer does not imply a PASS in another layer. Python and lexical results do not substitute for game parser/runtime/UI evidence.

## 7. Change and scope control

This evidence pass records the three authorized command outcomes and their qualifications. It does not:
- modify source, localization, tests, fixtures, workflows, or repository settings;
- retarget or rewrite Verification Plan v0.2;
- change PR #23 Ready-for-Review / Open state;
- claim CI success or infer workflow absence;
- establish parser/runtime/UI readiness;
- grant TEC-04, Workstream A, ORA, or release acceptance.

## 8. Closure

**Repository-level execution:** COMPLETE — 3/3 authorized commands PASS.

**Remaining gates:** CI, parser/runtime, and UI/in-game remain PENDING / BLOCKED pending their own evidence. The JSON command-metadata discrepancy and the two lexical findings remain explicitly recorded.

**Final status:** REPOSITORY-LEVEL PASS WITH RECORDED PROVENANCE / LAYER LIMITATIONS; TEC-04 ACCEPTANCE NOT ESTABLISHED.
