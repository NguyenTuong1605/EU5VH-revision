# EU5VH-COMMISSION-CI-02-001 — A2 Verification Workflow Dispatch Enhancement

- **Commission ID:** EU5VH-COMMISSION-CI-02-001
- **Version:** 0.2 (closure addendum; approved v0.1 scope preserved)
- **Status:** CLOSED — COMPLETED WITH RECORDED LIMITATIONS
- **Date prepared:** 2027-01-01
- **Commission authority:** Project Owner
- **Parent context:** Workstream A — TEC-02 / A2 verification evidence
- **Related Commission:** EU5VH-COMMISSION-WA-A2-001 v0.1
- **Repository:** `NguyenTuong1605/EU5VH-revision`
- **Related workflow:** `.github/workflows/a2-pinned-verification.yml`
- **Target verification commit (initial execution):** `9f8cac5f5312be0e10f6b57012c178cc623e3d92`
- **Planning branch:** `commission/ci-02-a2-workflow-dispatch`
- **Planning baseline:** `main` at branch creation; exact base SHA to be recorded in the execution record

## 1. Purpose

Establish a controlled, reproducible way to manually dispatch the A2 verification workflow against an explicitly supplied immutable Git commit SHA. The immediate objective is to obtain fresh CI evidence for PR #22 at the exact Project Owner-approved candidate/Commission state, rather than relying on historical results generated against a different pinned SHA.

The existing workflow is present on `verification/a2-actions-runner`, not on the repository default branch, and currently has only a narrowly scoped `push` trigger. It does not declare `workflow_dispatch` and checks out the historical fixed SHA `6576bfc89a1dec67f42bf0d97797bc43d3a895fa`. GitHub's manual-dispatch availability therefore cannot be assumed until the workflow definition is made available on the default branch and the trigger/input contract is implemented.

This Commission concerns verification orchestration and its evidence only. It does not alter the A2 implementation or expand TEC-02 acceptance.

## 2. Authorized scope — only after approval

Upon explicit Project Owner approval of this Commission:

1. Inspect and record the default branch, current workflow file locations, workflow history, existing runner branch, and current PR #22 HEAD before making changes.
2. Design and document a minimal workflow-dispatch contract that accepts a required full commit SHA as an input named `target_sha`.
3. Make the A2 verification workflow available from the repository default branch through a dedicated, reviewable pull request. Resolve the relationship with the existing `verification/a2-actions-runner` copy so there is one unambiguous canonical workflow and no accidental duplicate execution path.
4. Add a manual `workflow_dispatch` trigger with a required `target_sha` input. Preserve existing useful behavior only where it is intentional, documented and does not cause unintended runs.
5. Replace the hard-coded checkout target with the supplied `target_sha`. Validate that the input is a full 40-character hexadecimal commit SHA before checkout; fail closed on malformed input, missing commit, or checkout mismatch.
6. After checkout, record both requested and actual SHA and assert exact equality before running tests. Record workflow run ID, workflow ref, repository, runner OS, Python version, tool versions, and worktree cleanliness in the evidence artifact.
7. Preserve the existing A2 verification commands, pinned dependency versions, test semantics, artifact contents and retention policy unless a change is strictly required for safe dispatch. Any such deviation must be explained in the implementation record.
8. Keep permissions least-privilege and read-only for repository contents. Do not introduce secrets, write tokens, deployment permissions, `pull_request_target`, or privileged execution of untrusted code.
9. Add bounded validation for the dispatch input and document how an authorized operator selects and verifies the target SHA.
10. Run the workflow once against the initial target SHA recorded above, after the workflow change has been merged to the default branch and the dispatch interface is available. Capture the run URL, run ID, tested SHA, job logs, exit codes and artifact identity/hash.
11. Submit the implementation and execution evidence for Independent Review and Project Owner disposition.

## 3. Required design and safety decisions

The implementation plan must explicitly resolve:

- The repository default branch and the requirement that a manually dispatched workflow definition be present there.
- The canonical workflow path and retirement, retention or de-duplication of the existing runner-branch copy.
- Whether the existing `push` trigger remains necessary; if retained, the exact branch/path filter and rationale.
- Validation of `target_sha`, including malformed values, nonexistent commits and commits not reachable/fetchable in this repository.
- The distinction between the commit containing the workflow definition (`github.workflow_sha` / workflow ref context) and the commit actually checked out and tested.
- Least-privilege permissions, concurrency behavior, artifact naming and retention.
- Whether a run can be safely initiated from the default branch while checking out a PR head without granting write permissions.
- How to prevent the report from misrepresenting a workflow-definition SHA as the tested code SHA.

A successful workflow run is evidence only for the exact code SHA actually checked out. It is not, by itself, final TEC-02 acceptance, PR approval, merge authorization or Workstream A acceptance.

## 4. Deliverables

1. Workflow-dispatch design note and threat/permission review.
2. Updated canonical `a2-pinned-verification.yml` available on the default branch through a dedicated PR.
3. Input-validation and exact-checkout assertions.
4. Updated execution identity/evidence record distinguishing workflow-definition ref from tested code SHA.
5. Verification of least-privilege permissions and absence of unintended trigger paths.
6. Operator instructions for dispatching by full SHA.
7. Fresh workflow run against `9f8cac5f5312be0e10f6b57012c178cc623e3d92`, including run URL/ID, logs, exit codes and artifact hash.
8. Implementation summary and Independent Review evidence mapping results to this Commission.

## 5. Acceptance criteria

- **CI-02-AC-01:** The canonical workflow is present on the repository default branch, making manual dispatch available through GitHub Actions.
- **CI-02-AC-02:** The workflow exposes a required `target_sha` input and rejects malformed or unresolved SHA values.
- **CI-02-AC-03:** The checkout step uses the supplied SHA, not a hard-coded historical SHA or a moving branch name.
- **CI-02-AC-04:** The workflow asserts that the actual checked-out HEAD equals the requested full SHA before executing any verification command.
- **CI-02-AC-05:** Evidence clearly distinguishes the workflow-definition ref/SHA from the tested code SHA.
- **CI-02-AC-06:** Existing A2 test commands and their meaning are preserved; any necessary deviation is documented and separately assessed.
- **CI-02-AC-07:** Permissions remain least-privilege and read-only; no secret, write token, deployment permission or privileged trigger is introduced.
- **CI-02-AC-08:** Trigger filters and workflow-copy handling do not create accidental or duplicate runs.
- **CI-02-AC-09:** A fresh run completes for the exact target SHA `9f8cac5f5312be0e10f6b57012c178cc623e3d92`, with reproducible logs and retained artifacts, or a concrete blocker is recorded without claiming PASS.
- **CI-02-AC-10:** Run identity, environment, exit codes, artifact identity and artifact hash are recorded.
- **CI-02-AC-11:** All changes are submitted through a dedicated PR and independently reviewed; no direct push to `main`.
- **CI-02-AC-12:** The Project Owner retains authority over final disposition; successful CI does not automatically change PR state or authorize merge.

## 6. Explicit exclusions

- Changes to A2 inventory/extraction/comparison implementation, schemas, fixtures or A2 test semantics.
- Production inventory execution under Commission A1.
- Localization `.yml` edits, translation, terminology or glossary changes.
- Changes to source manifests, source baselines or historical evidence.
- Changes to branch protection, repository rulesets, repository secrets or organization settings.
- Automatic PR approval, Draft-to-Ready transition, merge, release, publication or distribution.
- Final TEC-02 acceptance, final Workstream A acceptance or ORA disposition changes.
- Any privileged workflow trigger or execution of untrusted PR code with write permissions.

## 7. Repository and change controls

Implementation must occur on a dedicated branch from a recorded `main` baseline and be submitted through a separate PR. It must not be folded into PR #22 or alter PR #22's Draft/Open state. Historical workflow runs, artifacts and evidence must remain unchanged. The existing historical run pinned to `6576bfc89a1dec67f42bf0d97797bc43d3a895fa` must remain attributed to that SHA and must not be relabeled as a run against the new target.

Any need to change repository permissions, branch protection, secrets, A2 implementation code or other excluded assets is a stop condition requiring a separate Project Owner decision and, where appropriate, a separate Commission.

## 8. Authorization boundary

**Historical authorization status at initial approval (2027-01-01): APPROVED — COMMISSIONED.**

The Project Owner explicitly approved Commission `EU5VH-COMMISSION-CI-02-001 v0.1` on 2027-01-01. This section preserves the original authorization record and its scope boundaries. Its approval status is historical and is superseded as the document's current status by the Commission Closure Addendum in Section 9.

All exclusions, stop conditions, change controls, acceptance criteria and evidence requirements in this Commission remained binding during execution. The original approval did not authorize changing PR #22 from Draft to Ready, merging PR #22, accepting TEC-02, changing repository settings, or declaring Workstream A complete. Those remained separate Project Owner decisions.

---

**End of historical v0.1 authorization text — superseded by Section 9 closure addendum**


## 9. Commission Closure Addendum — 2027-01-01

- **Closure basis:** Project Owner disposition recorded in PR #24 comment [#8277263721](https://github.com/NguyenTuong1605/EU5VH-revision/pull/24#issuecomment-8277263721), accepting Independent Review comment [#8277247073](https://github.com/NguyenTuong1605/EU5VH-revision/pull/24#issuecomment-8277247073).
- **Closure record:** `EU5VH-DEC-CI-02-001`.
- **Execution run:** [GitHub Actions run #53114434367](https://github.com/NguyenTuong1605/EU5VH-revision/actions/runs/53114434367).
- **Workflow-definition SHA:** `a09ff3ef58c28ed58845b47793cd37a9dab32d48`.
- **Requested and actual tested SHA:** `9f8cac5f5312be0e10f6b57012c178cc623e3d92` (exact match).
- **Artifact:** ID `18390369890`, 18 files, 35,863 bytes; SHA-256 `51f64833e47939e6dc238423c71cc1a229e62cfd60c2401721d78f5411f02524`; 30-day retention, expiry `2027-01-31T08:41:01Z`.
- **Execution result:** job completed successfully; syntax compilation, A2 unit suite (15/15), historical correction suite (53/53), corpus validation (49 fixtures), grammar scanner and representative JSON Schema validation (3 inventory artifacts + 1 drift report) all returned exit code 0.
- **PR #24:** merged to `main`; merge commit `a09ff3ef58c28ed58845b47793cd37a9dab32d48`.
- **PR #25:** merged to `verification/a2-actions-runner`; merge commit `6e76112523cde430bdb388a2b15e38da9d94f862`; legacy workflow copy confirmed absent from that branch.
- **Independent Review:** `PASS WITH RECORDED LIMITATIONS`.
- **Project Owner disposition:** `ACCEPTED`.

### 9.1 Acceptance-criteria disposition

| Criterion | Closure evidence / disposition |
|---|---|
| CI-02-AC-01 | PASS — canonical workflow present on `main`; PR #24 merged. |
| CI-02-AC-02 | PASS — required `target_sha` input and 40-character hexadecimal validation implemented and reviewed. |
| CI-02-AC-03 | PASS — checkout consumes the validated requested SHA. |
| CI-02-AC-04 | PASS — actual HEAD equality assertion occurs before verification commands. |
| CI-02-AC-05 | PASS — workflow-definition SHA and tested code SHA recorded separately. |
| CI-02-AC-06 | PASS WITH LIMITATION — verification command groups and semantics retained; standalone `validate-report` CLI invocation was not independently smoke-tested. |
| CI-02-AC-07 | PASS — read-only `contents: read`; checkout credentials not persisted; no privileged trigger or write permission introduced. |
| CI-02-AC-08 | PASS — canonical default-branch workflow established; legacy runner-branch copy retired via separate PR; historical run/artifact retained. |
| CI-02-AC-09 | PASS — fresh dispatch run completed successfully at the exact target SHA. |
| CI-02-AC-10 | PASS — run identity, environment, exit codes, artifact identity and independently checked SHA-256 recorded. |
| CI-02-AC-11 | PASS — implementation and retirement were submitted through separate PRs and independently reviewed before merge. |
| CI-02-AC-12 | PASS — Project Owner disposition recorded separately; no automatic PR #22 or TEC-02 disposition occurred. |

### 9.2 Limitations retained at closure

1. `TOOL_BEHAVIOR_TEST: NOT_RUN` remains explicitly NOT RUN.
2. The standalone `validate-report` CLI subcommand was not independently invoked as a workflow smoke test. Unit-level logic coverage must not be represented as standalone CLI execution.
3. The grammar scanner's observation of two unmatched closing `]` characters on line 324 of `source/general_tooltips_l_english.yml`, key `COUNTRY_TOOLTIP_RULER_AND_HEIR`, remains an existing lexical observation documented in `EU5_LOCALIZATION_GRAMMAR_EVIDENCE.md` §12.2. The scanner is not a game-parser validator; no repair or suppression was performed under CI-02.
4. Non-fatal environment warnings (jsonschema version-attribute deprecation and GitHub Actions Node.js 20 compatibility notice) were not test failures and were not expanded into this Commission.
5. Artifact retention is time-limited; the recorded artifact expiry is stated above. The artifact digest is the integrity identifier for the downloaded artifact checked during Independent Review.

### 9.3 Closure boundary

CI-02 is closed as a workflow-dispatch and bounded verification-evidence Commission, with the limitations above retained as part of its accepted record. Closure means the commissioned orchestration, execution, evidence review and Project Owner disposition are complete. It does **not** mean that A2 implementation is finally accepted under TEC-02, that TEC-02 is closed, or that Workstream A is accepted.

No production inventory was executed under A1. No localization `.yml`, source manifest, A2 implementation, test semantics, historical run or artifact was modified by this closure pass. PR #22 remains outside this Commission and its state is not changed.

---

**Commission closure:** CLOSED — COMPLETED WITH RECORDED LIMITATIONS  
**TEC-02 final acceptance:** NOT GRANTED  
**A1 production inventory authorization:** NOT GRANTED  
**PR #22 Ready/merge authorization:** NOT GRANTED  
**Workstream A / ORA final acceptance:** NOT GRANTED
