# CI-02 — A2 Verification Workflow Dispatch Design

- **Commission:** `EU5VH-COMMISSION-CI-02-001 v0.1`
- **Status:** IMPLEMENTATION SUBMITTED — DRAFT PRs #24/#25 — PENDING INDEPENDENT REVIEW
- **Date:** 2027-01-01
- **Repository:** `NguyenTuong1605/EU5VH-revision`
- **Default branch baseline:** `main` at `f63d01396509b0e0a678cbb28c4c616cefa80549`
- **Implementation branch:** `commission/ci-02-a2-workflow-dispatch-impl`
- **Initial target SHA:** `9f8cac5f5312be0e10f6b57012c178cc623e3d92`
- **Main implementation PR:** [#24](https://github.com/NguyenTuong1605/EU5VH-revision/pull/24) — Draft/Open, targets `main`.
- **Legacy workflow retirement PR:** [#25](https://github.com/NguyenTuong1605/EU5VH-revision/pull/25) — Draft/Open, targets `verification/a2-actions-runner`.
- **Workflow implementation commit (PR #24):** `65f66c57746dd526be3342fe49e6c33490a7b440`.
- **Documentation correction commit:** `72dd0eca3311b95ad08d62b6b601ed12412fc66e` (updates the implementation commit reference; the PR head advances when this correction is committed).
- **Legacy retirement PR head:** `4e5edf327a417e383d50ae9c4b023d94a519e819`.

## 1. Current-state findings

1. The repository default branch is `main`; the latest baseline recorded before implementation was `f63d01396509b0e0a678cbb28c4c616cefa80549`.
2. The existing workflow file was found on `verification/a2-actions-runner`, not on `main`.
3. The existing workflow has a `push` trigger restricted to the runner branch and changes to this workflow path. It checks out the fixed historical SHA `6576bfc89a1dec67f42bf0d97797bc43d3a895fa`.
4. The exact target commit `9f8cac5f5312be0e10f6b57012c178cc623e3d92` exists in the repository. At inspection time, no `pull_request` workflow run and no combined status checks were associated with that SHA.
5. No connected GitHub action for creating a new workflow-dispatch run was exposed to this execution environment. This is an execution limitation, not evidence that GitHub Actions itself cannot dispatch the workflow.

## 2. Dispatch contract

- Canonical workflow path on the default branch: `.github/workflows/a2-pinned-verification.yml`.
- Trigger: `workflow_dispatch` only.
- Required input: `target_sha`, a full 40-character hexadecimal commit SHA.
- Dispatch must select the default branch as the workflow-definition ref. A runtime guard rejects dispatches whose `GITHUB_REF` is not the default branch.
- The input is validated before checkout and normalized to lowercase.
- Checkout uses the normalized supplied SHA, with `fetch-depth: 0` and `persist-credentials: false`.
- After checkout, the job verifies that the requested object is a commit and asserts `git rev-parse HEAD` equals the requested SHA before executing verification commands.
- The workflow-definition SHA/ref and the tested code SHA are recorded separately. They must never be conflated.

## 3. Security and execution controls

- Workflow permissions remain `contents: read`.
- No repository secrets, write token, deployment permission, `pull_request_target`, or privileged trigger is introduced.
- Dispatch input is passed to shell through an environment variable, not interpolated into shell source.
- The checkout step consumes the validated step output.
- Checkout credentials are not persisted.
- Each run receives a unique concurrency group based on `github.run_id`; one dispatch does not cancel or replace another.
- Evidence initialization occurs before validation so malformed input or checkout failure can still leave a diagnostic artifact.
- Artifact retention remains 30 days. The artifact name includes run ID and target SHA.
- The existing test commands, pinned Python version, pinned `jsonschema` version, synthetic fixture logic and verification semantics are retained.

## 4. Legacy runner-branch copy

The historical runner-branch workflow copy is being retired through a separate PR targeting `verification/a2-actions-runner`. This avoids retaining two active workflow definitions at the same path with different trigger contracts. The canonical workflow is added to `main` through the main implementation PR and is manual-dispatch-only, guarded to require `main` as its workflow-definition ref.

The retirement PR deletes only the legacy workflow definition. It does not delete, rewrite or relabel the historical workflow run, logs or artifact. Both PRs remain independently reviewable; neither is merged by this implementation step.

## 5. Target and evidence boundary

The initial bounded run target remains exactly:

`9f8cac5f5312be0e10f6b57012c178cc623e3d92`

A successful run can establish only that the listed checks passed for the exact SHA actually checked out. It does not establish final TEC-02 acceptance, PR #22 review approval, Draft-to-Ready authorization, merge authorization, or Workstream A acceptance.

## 6. Known operational limitation

The connected GitHub tools available during implementation expose workflow-run listing, status, logs and artifact retrieval, but no action to create a new `workflow_dispatch` run. After the workflow PR is merged to `main`, an authorized operator must initiate the bounded dispatch in GitHub Actions unless a supported dispatch action becomes available. No run will be claimed until a real run ID and run URL are returned by GitHub.

## 7. Review checklist

- [ ] Independent Review of PR #24 and PR #25 completed.
- [ ] PR #24 merged to `main` and canonical workflow confirmed on default branch.
- [ ] PR #25 merged to `verification/a2-actions-runner` and legacy copy confirmed retired.
- [ ] Required `target_sha` input and malformed-SHA rejection verified.
- [ ] Default-branch dispatch guard verified.
- [ ] Exact SHA checkout and post-checkout equality assertion verified.
- [ ] Workflow-definition SHA distinguished from tested SHA.
- [ ] Read-only permissions and no privileged triggers verified.
- [ ] Legacy runner-branch workflow copy retired through its separate PR; historical run and artifact remain intact.
- [ ] Existing verification commands and fixture semantics compared against the historical workflow.
- [ ] Fresh run for the exact target SHA collected, or concrete dispatch blocker recorded.
- [ ] Logs, exit codes, artifact identity and SHA-256 recorded.
