# EU5VH-DEC-CI-02-001 — CI-02 Commission Closure Decision

- **Decision ID:** EU5VH-DEC-CI-02-001
- **Commission:** EU5VH-COMMISSION-CI-02-001 v0.1 (closure addendum v0.2)
- **Decision date:** 2027-01-01
- **Decision authority:** Project Owner
- **Repository:** `NguyenTuong1605/EU5VH-revision`
- **Status:** APPROVED — COMMISSION CLOSED WITH RECORDED LIMITATIONS

## 1. Decision

The Project Owner's disposition ACCEPTED the CI-02 Independent Review result recorded in PR #24 comment [#8277247073](https://github.com/NguyenTuong1605/EU5VH-revision/pull/24#issuecomment-8277247073). The disposition was recorded in [comment #8277263721](https://github.com/NguyenTuong1605/EU5VH-revision/pull/24#issuecomment-8277263721).

The CI-02 Commission is therefore closed as **COMPLETED WITH RECORDED LIMITATIONS**. This decision closes only the workflow-dispatch enhancement, its bounded verification execution, evidence review and owner disposition.

## 2. Accepted execution evidence

| Evidence item | Accepted record |
|---|---|
| Workflow run | [#53114434367](https://github.com/NguyenTuong1605/EU5VH-revision/actions/runs/53114434367), event `workflow_dispatch`, job completed success |
| Workflow-definition SHA | `a09ff3ef58c28ed58845b47793cd37a9dab32d48` |
| Requested target SHA | `9f8cac5f5312be0e10f6b57012c178cc623e3d92` |
| Actual tested SHA | `9f8cac5f5312be0e10f6b57012c178cc623e3d92` — exact match |
| Environment | Ubuntu 24.04.5; Python 3.14.2; jsonschema 4.26.0 |
| A2 unit suite | 15/15 PASS; exit 0 |
| Historical correction suite | 53/53 PASS; exit 0 |
| Python syntax | PASS; exit 0 |
| Corpus validation | 49 fixtures PASS; exit 0 (41 classified executable, 8 evidence-only) |
| Grammar scanner | PASS; exit 0 |
| Representative JSON Schema validation | Draft 2020-12; 3 inventory artifacts + 1 drift report PASS; exit 0 |
| Overall run | Exit code 0 |
| Artifact | ID `18390369890`; 18 files; 35,863 bytes; SHA-256 `51f64833e47939e6dc238423c71cc1a229e62cfd60c2401721d78f5411f02524`; 30-day retention, expiry 2027-01-31 08:41:01 UTC |

The downloaded artifact's SHA-256 was independently recomputed and matched the GitHub-reported digest.

## 3. Delivery and review record

- **PR #24** — canonical workflow added to `main`, merged at `a09ff3ef58c28ed58845b47793cd37a9dab32d48`.
- **PR #25** — legacy runner-branch workflow copy removed, merged at `6e76112523cde430bdb388a2b15e38da9d94f862`.
- Independent Review comment [#8277247073](https://github.com/NguyenTuong1605/EU5VH-revision/pull/24#issuecomment-8277247073): **PASS WITH RECORDED LIMITATIONS**.
- Project Owner disposition comment [#8277263721](https://github.com/NguyenTuong1605/EU5VH-revision/pull/24#issuecomment-8277263721): **ACCEPTED**.

The review confirmed exact requested/tested SHA identity, successful run/job and test exit codes, artifact digest, default-branch workflow placement, legacy-copy retirement, read-only permissions and unchanged PR #22 state.

## 4. Recorded limitations

1. `TOOL_BEHAVIOR_TEST: NOT_RUN` remains NOT RUN.
2. The standalone `validate-report` CLI subcommand was not independently invoked as a workflow smoke test. Unit-level logic tests do not establish standalone CLI execution.
3. The grammar scanner's two unmatched closing `]` observations on line 324 of `source/general_tooltips_l_english.yml`, key `COUNTRY_TOOLTIP_RULER_AND_HEIR`, remain documented in `EU5_LOCALIZATION_GRAMMAR_EVIDENCE.md` §12.2. This lexical observation is not a game-parser validation result; no repair or suppression occurred under CI-02.
4. Non-fatal jsonschema deprecation and GitHub Actions Node.js 20 compatibility warnings remain maintenance observations, not failed tests.
5. The 41 executable / 8 evidence-only corpus split describes fixture classification; it does not claim all 41 fixtures were individually executed as tests.

These limitations are accepted as recorded constraints of this Commission closure. They are not silently waived, reclassified as PASS, or expanded into claims of game-runtime correctness.

## 5. Explicit boundaries and non-effects

This decision does **not**:
- grant final TEC-02 acceptance or close TEC-02;
- authorize or execute A1 production inventory;
- change PR #22 from Draft to Ready, merge it, or otherwise alter its lifecycle;
- accept Workstream A, ORA criteria, residual risk or release readiness;
- authorize localization edits, source-manifest changes, A2 implementation changes or test-semantic changes.

PR #22 remains OPEN / DRAFT / NOT MERGED at target SHA `9f8cac5f5312be0e10f6b57012c178cc623e3d92` as independently re-fetched during closure.

## 6. Closure

**CI-02 Commission:** CLOSED — COMPLETED WITH RECORDED LIMITATIONS  
**Independent Review:** PASS WITH RECORDED LIMITATIONS  
**Project Owner disposition:** ACCEPTED  
**TEC-02 final acceptance:** NOT GRANTED  
**A1 production inventory:** NOT AUTHORIZED / NOT EXECUTED  
**PR #22 Ready/merge:** NOT AUTHORIZED  
**Workstream A / ORA final acceptance:** NOT GRANTED
