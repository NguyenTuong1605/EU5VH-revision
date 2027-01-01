# EU5VH-COMMISSION-WA-A3-001 — TEC-04 CI, Parser/Runtime and UI Verification

- **Commission ID:** EU5VH-COMMISSION-WA-A3-001
- **Version:** 0.1
- **Status:** APPROVED — COMMISSIONED
- **Date prepared:** 2027-01-01
- **Commission authority:** Project Owner
- **Parent Commission:** EU5VH-COMMISSION-ORA-CORRECTION-001 v0.1
- **Workstream:** A — Technical Readiness
- **Criterion:** TEC-04
- **Repository:** `NguyenTuong1605/EU5VH-revision`
- **Planning baseline:** `39556907c11b8df057a6133ae1cac66ecd7e891e`
- **Related report:** EU5VH-TEC-04 v0.3

## 1. Purpose

Establish current, commit-pinned verification evidence for the technical test layers relevant to TEC-04, while preserving the distinction between repository tests, CI, localization parser/runtime behavior and in-game UI behavior.

The historical three-command Execution Verification at `81cf1c005be87372d7b39770c54dc9d650b5ad69` remains historical evidence and must not be reattributed to the PR #18 merge commit.

## 2. Authorized scope — only after approval

Upon approval of this Commission:

### 2.1 Repository and CI evidence

- Record the exact `main` commit and repository state at the start of verification.
- Inspect GitHub Actions workflow definitions, enablement, applicable workflow runs, check runs and commit statuses for the selected commit.
- Distinguish absent workflows, disabled workflows, no runs, pending checks, failed checks and successful checks.
- Run only existing, relevant repository test commands that are explicitly listed in the approved execution plan.
- Record exact commands, environment, exit codes, outputs and tested SHA.
- Do not modify CI workflows, branch protection, rulesets or repository settings under this Commission.

### 2.2 Parser/runtime feasibility and evidence

- Determine whether a compatible game build, localization parser or supported runtime test environment is available.
- Record exact game/build/parser versions, environment prerequisites and test ownership.
- If a parser/runtime test can be performed within the approved environment, define and execute a bounded protocol using approved test data only.
- If no valid runtime is available, record the specific blocker and the evidence needed to remove it. Do not substitute lexical scans or Python tests for parser/runtime evidence.

### 2.3 UI/in-game feasibility and evidence

- Determine whether a supported game installation and reproducible test environment are available.
- Define a bounded UI test protocol covering text wrapping, overflow, clipping, context, rendering and visible runtime errors, where applicable.
- Capture exact build, settings, tested localization artifacts, reproduction steps and evidence.
- If in-game testing is unavailable, classify it as NOT TESTED / BLOCKED and identify the missing prerequisites.

## 3. Required evidence separation

The report must maintain distinct dispositions for:

1. Existing repository unit/regression tests.
2. Corpus/fixture validation, including fixtures that are evidence-only or explicitly not executed.
3. Source-manifest and lexical scanner verification.
4. GitHub Actions CI, check runs and commit statuses.
5. Game localization parser/runtime validation.
6. UI/in-game display validation.

A PASS in one layer does not imply a PASS in another. Empty CI results are NOT VERIFIED, not PASS. Historical transcripts remain pinned to their original SHA. No test result may be described as current unless its exact tested commit is recorded.

## 4. Deliverables

1. Verification plan listing exact commands, target SHA and expected evidence.
2. Repository/CI status record with source references and timestamps.
3. Fresh execution transcript for approved existing tests, if run.
4. Parser/runtime feasibility assessment and test report, or a specific blocker record.
5. UI/in-game feasibility assessment and test report, or a specific blocker record.
6. Updated TEC-04 Regression Verification Report.
7. Updated Technical Issue Register for new or resolved evidence gaps.
8. Execution summary mapping each TEC-04 evidence layer to PASS / OPEN / NOT VERIFIED / NOT TESTED, with rationale.

## 5. Acceptance criteria

- **A3-AC-01:** The exact repository commit under review is recorded.
- **A3-AC-02:** CI workflows, check runs and statuses are reported from verifiable GitHub evidence; absence is not represented as success.
- **A3-AC-03:** Each executed command has exact invocation, environment, exit code and output evidence.
- **A3-AC-04:** Historical execution evidence remains tied to its original SHA and is not presented as a fresh run.
- **A3-AC-05:** Parser/runtime validation is either supported by a reproducible test report or explicitly marked NOT TESTED / BLOCKED with concrete prerequisites.
- **A3-AC-06:** UI/in-game validation is either supported by reproducible test evidence or explicitly marked NOT TESTED / BLOCKED with concrete prerequisites.
- **A3-AC-07:** Test layers and their limitations are kept separate; no cross-layer inference is made.
- **A3-AC-08:** No CI workflow, repository protection setting, localization file, game source or production artifact is modified.
- **A3-AC-09:** All unresolved issues and limitations are recorded in the relevant deliverables.
- **A3-AC-10:** Results are submitted to the Project Owner; the executor does not self-dispose TEC-04.

## 6. Explicit exclusions

- New executable code, helper scripts, test harnesses or fixtures. If these become necessary, stop and request a separate Commission.
- Changes to CI workflows, branch protection, rulesets, repository settings or game build configuration.
- Localization `.yml` edits, translation, terminology approval or production work.
- Source manifest, pinned source baseline or historical evidence changes.
- Game engine/parser modifications or third-party reverse engineering.
- Release, publication, distribution or residual-risk acceptance.
- Final Workstream A acceptance or ORA disposition changes.

## 7. Execution controls

Before running any test, publish or record a verification plan that identifies the exact commit, commands, test layers, environment and expected artifacts. Do not rerun historical commands merely to make a report appear current; run them only if they are relevant and included in the approved plan. Preserve all existing evidence unchanged.

If a test requires unavailable proprietary assets, a game installation, credentials, permissions or hardware, record the dependency and stop that test rather than simulating a result.

## 8. Authorization boundary

**Current status: APPROVED — COMMISSIONED.**

No test command, CI mutation, parser/runtime test, UI/in-game test or environment modification is authorized by this draft. Execution begins only after explicit Project Owner approval of this Commission and the applicable verification plan.

Approval of A3 does not authorize code changes, localization production, release, residual-risk acceptance or final Workstream A acceptance.

---

**End of Approved Commission**


## 9. Project Owner approval and verification-plan gate

**Decision:** APPROVED — COMMISSIONED by the Project Owner on 2027-01-01.

This approval authorizes the bounded feasibility assessment and verification scope in this Commission. Before running any test command or performing parser/runtime or UI/in-game testing, the executor must publish or record the verification plan required by Section 7, including exact target SHA, commands, layers, environment and expected evidence. Tests not covered by that plan are not authorized. Unavailable proprietary assets, game installation, credentials, permissions or hardware remain blockers; no simulated PASS is permitted. Approval does not establish TEC-04 PASS or final Workstream A acceptance.
