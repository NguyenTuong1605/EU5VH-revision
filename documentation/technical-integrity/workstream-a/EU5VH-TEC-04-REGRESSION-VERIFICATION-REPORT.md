# EU5VH-TEC-04 — Regression Verification Report

- **Document ID:** EU5VH-TEC-04
- **Version:** 0.3
- **Status:** DRAFT — EXECUTION VERIFIED AT PINNED SHA; RUNTIME AND CI EVIDENCE NOT ESTABLISHED
- **Commission:** EU5VH-COMMISSION-ORA-CORRECTION-001 v0.1
- **Workstream:** A — Technical Readiness
- **Criteria:** TEC-04
- **Owner:** Project Owner
- **Prepared by:** AI Localization Partner
- **Original test baseline SHA:** `edc8de61c1ee2120871a1442aed48a4c84aa814e`
- **Execution Verification SHA:** `81cf1c005be87372d7b39770c54dc9d650b5ad69`
- **Report date:** 2027-01-01

## 1. Evidence boundary

This report distinguishes (a) historical test claims from the original PR #18 submission, (b) the subsequent Execution Verification performed at a pinned commit and published in PR #18, and (c) validation layers that remain outside the available evidence.

The Execution Verification was performed at exact repository HEAD `81cf1c005be87372d7b39770c54dc9d650b5ad69`. The published record identifies a clean detached checkout before and after testing, Python 3.14.2, all three exact commands, complete stdout/stderr transcripts, and numeric exit codes. The evidence was published in nine consecutive PR comments beginning with comment `8274314962` and ending with comment `8274318268`. The scanner stdout is split across seven consecutive comments.

The transcript and JSON output remain temporary files in the execution environment and were not committed to the repository. Their complete textual contents were published in the PR comments. The publication did not rerun tests or modify repository files.

## 2. Execution environment and checkout identity

| Field | Recorded value |
|---|---|
| Repository | `NguyenTuong1605/EU5VH-revision` |
| Branch/checkout | Detached checkout at the required exact SHA |
| Tested HEAD | `81cf1c005be87372d7b39770c54dc9d650b5ad69` |
| OS/kernel | `Linux 6.8.0-1073-azure x86_64` |
| Python | `3.14.2` |
| `git status --porcelain=v1` before tests | Empty output — clean |
| `git status --porcelain=v1` after tests | Empty output — clean |
| Tracked repository files changed by execution | None |

The recorded identity command returned the required SHA. No commit was created by the test execution or evidence-publication step.

## 3. Execution results

### 3.1 Correction Pass suite

Exact command:

```text
python3 tests/test_correction_pass.py --json-out /tmp/eu5vh-correction-pass-negative-results.json
```

- **Exit code:** `0`
- **stdout:** empty
- **stderr:** complete unittest transcript published in PR comment `8274314962`
- **Result:** **PASS — 53 tests run, 53 passed, 0 failed**
- **JSON output:** `/tmp/eu5vh-correction-pass-negative-results.json`

### 3.2 Corpus validation

Exact command:

```text
python3 tests/validate_corpus_v0_2.py
```

- **Exit code:** `0`
- **stdout:** complete validator output published in PR comment `8274314962`
- **stderr:** empty
- **Result:** **PASS**
- **Fixture counts:** 49 total; 41 executable; 8 evidence-only
- **Retained v0.1 baseline:** 21/21 fixture objects unchanged
- **Important layer boundary:** validator reports `TOOL_BEHAVIOR_TEST: NOT_RUN`; it validates corpus structure and fixture assertions but does not itself execute the separate tool-behavior test suite.

### 3.3 Pinned grammar scanner and manifest verification

Exact command:

```text
python3 tests/scan_grammar_evidence_v0_1.py
```

- **Exit code:** `0`
- **stdout:** complete scanner JSON output published in PR comments `8274315361` through `8274317956` (seven consecutive chunks)
- **stderr:** empty
- **Result:** **PASS — 584/584 manifest paths, byte sizes and Git blob identities verified**
- **Pinned source commit:** `f00d85d3c54c3f138d0034020319c7b53dc58815`
- **Pinned source tree:** `e773aec22190b5e53a95ce136fb4d01e1f630e1b`
- **Lexical survey:** 584 files; 22,075,727 bytes; 253,404 normal-key entries; 0 intra-file duplicate collisions; 0 cross-file duplicate collisions; 0 unclassified key lines; 2 unmatched closing brackets.

The scanner is a pinned manifest/source lexical-survey tool. It does not establish game parser/runtime correctness and does not perform arbitrary source/target key migration.

## 4. Transcript and artifact integrity record

The execution record identifies these temporary artifacts:

- `/tmp/eu5vh-check1.stdout`
- `/tmp/eu5vh-check1.stderr`
- `/tmp/eu5vh-check2.stdout`
- `/tmp/eu5vh-check2.stderr`
- `/tmp/eu5vh-check3.stdout`
- `/tmp/eu5vh-check3.stderr`
- `/tmp/eu5vh-correction-pass-negative-results.json`

The published SHA-256 values are:

| Artifact | SHA-256 |
|---|---|
| `eu5vh-check1.stdout` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `eu5vh-check1.stderr` | `eb649060809a7864119b0d86f07022cb0fdfd432a266cc1dba60439503464e61` |
| `eu5vh-check2.stdout` | `b9cca671d06414feaadd20cfb99cd9233605d3f0794e360c13643eb4b5943b83` |
| `eu5vh-check2.stderr` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `eu5vh-check3.stdout` | `49edda64870a83b2616decb853b2eadd9eb21d66cbc421913f012d073ff09e82` |
| `eu5vh-check3.stderr` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `eu5vh-correction-pass-negative-results.json` | `bdca04f599b764872ab396e589ab37ca488ea452880151b2324a84bcb11e0aac` |

These hashes and transcript contents are reported from the published execution record; the temporary files themselves are not stored in the repository. The complete transcript is accessible through the consecutive PR comments listed above.

## 5. Historical claims versus pinned verification

The original submission reported a 53/53 correction-suite pass, corpus validation pass and 584/584 scanner verification against initial baseline `edc8de61c1ee2120871a1442aed48a4c84aa814e`. It also referred to a further rerun without recording its exact SHA. That historical post-documentation claim remains **NOT independently verifiable** and is not used as the basis for the pinned result in this report.

The later Execution Verification at `81cf1c005be87372d7b39770c54dc9d650b5ad69` is a separate, commit-identified run with a published transcript. It supersedes the earlier uncertainty for the three specified commands at that exact SHA; it does not retroactively identify the missing SHA of the historical rerun.

## 6. Test layers and limitations

- The correction suite is a separate 53-test execution layer.
- Corpus validation covers 49 fixtures (41 executable, 8 evidence-only) and the retained v0.1 baseline; it reports `TOOL_BEHAVIOR_TEST: NOT_RUN`.
- The scanner verifies the pinned source manifest and lexical source survey only.
- The scanner reports two unmatched closing brackets. These are lexical findings and do not alone prove runtime parser failure.
- No game executable/parser-runtime test is evidenced.
- No localization UI, in-game integration, or runtime display test is evidenced.
- GitHub CI status/workflow evidence is **NOT VERIFIED**; the local command results are not CI results.

## 7. Current disposition

**Execution Verification for the three specified commands: PASS at exact SHA `81cf1c005be87372d7b39770c54dc9d650b5ad69`, based on the published execution transcript.**

This is not a claim of full technical readiness. Runtime/parser/UI validation and CI evidence remain unestablished. TEC-02 key-level source/target drift remains outside this Commission and requires a separate Commission. The TEC-02 file-inventory procedure commands themselves were not executed by this test run.

No result in this report authorizes source edits, localization production, integration, release, residual-risk acceptance, or a change to ORA dispositions.
