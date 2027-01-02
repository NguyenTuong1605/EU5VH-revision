# EU5VH-TEC-04 — Verification Plan 001

- **Document ID:** EU5VH-TEC-04-VERIFICATION-PLAN-001
- **Version:** 0.2
- **Status:** DRAFT — PRE-EXECUTION CORRECTION RECORDED; ENVIRONMENT GATE OPEN; TEST EXECUTION NOT STARTED
- **Commission:** EU5VH-COMMISSION-WA-A3-001 v0.1
- **Plan preparation baseline:** f63d01396509b0e0a678cbb28c4c616cefa80549
- **Prepared:** 2027-01-01

## 1. Purpose

Define a commit-pinned verification protocol for the repository test, corpus, lexical scanner, GitHub CI, parser/runtime and UI/in-game layers. This plan does not claim any test was run.

## 2. Target commit and scope

Initial plan target:
- Repository: NguyenTuong1605/EU5VH-revision
- Branch: main
- Exact commit SHA: f63d01396509b0e0a678cbb28c4c616cefa80549
- Exact Git tree SHA: `1cfe851653215bddc4e097b2bc20db82a79f8063` (resolved from GitHub Git Commit API for the exact target commit; this identifies the immutable tree object, not a local checkout state)

This target is the pre-A2-implementation baseline. It must not be substituted for a later A2 implementation commit. If the purpose of verification is to verify the A2 tool, create a new plan revision pinned to the exact A2 candidate SHA and list the new tool-specific commands. Do not silently retarget this plan.

## 3. Execution environment

### 3.1 Correction-pass environment record — 2027-01-01

| Field | Observed value | Evidence / disposition |
|---|---|---|
| Verification target commit | `f63d01396509b0e0a678cbb28c4c616cefa80549` | Exact target recorded in §2 |
| Verification target tree | `1cfe851653215bddc4e097b2bc20db82a79f8063` | Returned by GitHub Git Commit API; immutable tree identity resolved |
| Access surface used for this correction | GitHub Connector API | Repository metadata and file content only |
| Local OS / version | NOT OBSERVED | No local execution host or shell session available in this correction pass |
| Python version | NOT OBSERVED | No interpreter queried |
| Git version | NOT OBSERVED | No local Git executable queried |
| Checkout mode / working directory | NOT ESTABLISHED | No detached checkout created or inspected |
| Clean / dirty state before and after | NOT OBSERVED | No working tree available to inspect |
| EU5 game build / parser-runtime assets | NOT ASSESSED | Outside this documentation-only correction pass |
| Test execution | NOT RUN | This pass is documentation-only and does not authorize or execute tests |

**Environment gate:** OPEN / BLOCKED. The immutable target tree identity is resolved, but a real execution host must still provide a clean detached checkout and record OS, Python, Git, working directory, clean/dirty state, game build/assets availability and access boundaries before any test command. Do not infer these values from the GitHub API or this review environment.

### 3.2 Required execution-host record

Before execution, record:
- operating system and version;
- Python version;
- Git version;
- repository URL and exact checkout state;
- clean/dirty status before and after;
- exact commit and tree SHA;
- command working directory;
- available game installation/build and parser/runtime assets, if any;
- permissions and test data boundaries.

Use a clean detached checkout of the target SHA. No source or localization files may be modified.

## 4. Repository test commands

The following existing commands are proposed for this baseline:

| Layer | Exact command | Expected evidence |
|---|---|---|
| Correction regression suite | python3 tests/test_correction_pass.py --json-out /tmp/eu5vh-a3-0001-correction-pass.json (first confirm the path does not exist) | Full stdout/stderr, exit code, test count and JSON artifact hash |
| Corpus validation | python3 tests/validate_corpus_v0_2.py | Full stdout/stderr, exit code, fixture totals and validator disposition |
| Pinned source scanner | python3 tests/scan_grammar_evidence_v0_1.py | Full stdout/stderr, exit code, manifest/source identity and lexical findings |

The JSON output path is fixed as /tmp/eu5vh-a3-0001-correction-pass.json; confirm it does not exist before execution and never overwrite an existing artifact. Commands are run separately and their exact results recorded. The corpus validator's TOOL_BEHAVIOR_TEST: NOT_RUN remains a distinct result; do not represent corpus validation as a behavior-test pass.

## 5. GitHub CI evidence

For the exact target SHA, inspect:
- enabled/disabled workflow definitions;
- applicable workflow runs for the commit;
- check runs;
- commit statuses;
- timestamps, conclusions and links to run/check evidence.

Classify separately: no workflow, disabled workflow, no run, queued/in-progress, failed, cancelled, skipped and successful. Empty results are NOT VERIFIED, not PASS. Do not enable workflows or change repository settings under A3.

### 5.1 Initial CI lookup — 2027-01-01

For the exact target commit f63d01396509b0e0a678cbb28c4c616cefa80549, the connected GitHub metadata lookup returned:
- Combined commit statuses: empty array.
- Push-event workflow runs for the exact SHA: empty array.

Disposition: **CI NOT VERIFIED**. Empty status/run collections do not establish that no workflow exists, that workflows are disabled, or that CI passed. Workflow-definition and enablement inspection remains pending.

## 6. Parser/runtime feasibility

At plan execution, determine whether a supported EU5 game build and localization parser/runtime test interface are available. Record exact build/version, platform, prerequisites, ownership and permitted test data.

If available, publish a separate bounded protocol before execution, with test cases, expected observations, logs and failure criteria. If unavailable, record NOT TESTED / BLOCKED and identify the required game build, installation, assets, access or operator. Lexical scanner and Python tests cannot substitute for parser/runtime validation.

## 7. UI/in-game feasibility

Determine whether a supported game installation and reproducible UI environment are available. If available, define a bounded test protocol for text rendering, wrapping, overflow, clipping, context and visible runtime errors; capture build/settings, localization artifact identities, reproduction steps and evidence. If unavailable, record NOT TESTED / BLOCKED with concrete prerequisites. Do not simulate results.

## 8. Evidence package

For each executed command, retain:
- exact command and working directory;
- exact commit and tree SHA;
- environment versions;
- exit code;
- complete stdout and stderr;
- artifact paths and SHA-256 values;
- deviations, blockers and rerun rationale.

For GitHub CI, retain workflow/check/run identifiers and timestamps. For parser/runtime/UI, retain exact game build, reproduction protocol and primary evidence.

## 9. Acceptance and reporting rules

- No test is considered current without an exact tested SHA.
- Each layer receives its own PASS / FAIL / NOT VERIFIED / NOT TESTED / BLOCKED disposition.
- Historical execution at 81cf1c005be87372d7b39770c54dc9d650b5ad69 remains historical and is not reattributed to this plan's target.
- A pass in one layer does not imply a pass in another.
- This plan does not authorize CI workflow changes, branch protection changes, source/localization edits, game engine modifications, release or residual-risk acceptance.
- Results must be submitted to the Project Owner; the executor does not self-dispose TEC-04.

## 10. Execution authorization state

No command or test has been run under this plan. The plan is prepared for Project Owner review/recording before execution. The target tree SHA is resolved in v0.2. The execution-host environment record and exact temporary JSON output path must be verified before the first command. If the verification target changes, issue a new plan revision rather than editing the evidence identity after execution.
