# EU5VH-TEC-04 — Regression Verification Report

- **Document ID:** EU5VH-TEC-04
- **Version:** 0.2
- **Status:** DRAFT — HISTORICAL EXECUTION CLAIMS RECORDED; POST-CORRECTION RUN NOT VERIFIED
- **Commission:** EU5VH-COMMISSION-ORA-CORRECTION-001 v0.1
- **Workstream:** A — Technical Readiness
- **Criteria:** TEC-04
- **Owner:** Project Owner
- **Prepared by:** AI Localization Partner
- **Original test baseline SHA:** `edc8de61c1ee2120871a1442aed48a4c84aa814e`
- **Correction-pass commit containing this revision:** not yet established at authoring time
- **Post-correction test SHA:** **NOT RUN / NOT VERIFIED**
- **Report date:** 2027-01-01

## 1. Evidence boundary

This report distinguishes execution claims present in the original PR #18 submission from verification performed during the current correction pass.

The original PR submission records a test run against repository commit `edc8de61c1ee2120871a1442aed48a4c84aa814e`. It also states that the same three commands were rerun after the original four documentation files were added, but it does not identify the exact post-documentation repository HEAD SHA or provide an independently accessible execution transcript tied to that SHA.

The current correction pass has been performed through GitHub repository file operations. No shell, local repository checkout, or Python execution environment for this repository was available to this reviewer. Consequently, no tests have been executed by this reviewer against the correction-pass commit, and no post-correction test SHA can truthfully be supplied.

The historical result claims below are therefore retained as claims from the submitted report, not upgraded to independently verified results.

## 2. Original submitted environment and baseline

The original submission records:

- Python: `3.14.2`
- OS: `Linux 6.8.0-1073-azure x86_64`
- Repository: `NguyenTuong1605/EU5VH-revision`
- Branch: `corrective/workstream-a-technical-readiness`
- Initial tested HEAD: `edc8de61c1ee2120871a1442aed48a4c84aa814e`
- Working tree at that initial HEAD: reported clean

These environment details are not independently reproduced in this correction pass.

## 3. Original submitted commands and reported results

The original PR #18 report states that the following commands were executed:

```bash
python3 tests/test_correction_pass.py --json-out tests/correction_pass_negative_results.json
python3 tests/validate_corpus_v0_2.py
python3 tests/scan_grammar_evidence_v0_1.py
```

| Command | Result reported in original submission | Current verification status |
|---|---|---|
| `python3 tests/test_correction_pass.py --json-out tests/correction_pass_negative_results.json` | Exit 0; 53/53 PASS | Historical claim; not rerun in this correction pass |
| `python3 tests/validate_corpus_v0_2.py` | Exit 0; corpus validation PASS | Historical claim; not rerun in this correction pass |
| `python3 tests/scan_grammar_evidence_v0_1.py` | Exit 0; 584/584 source files verified | Historical claim; not rerun in this correction pass |

The original report also claims a subsequent rerun after its initial documentation changes. Because the exact commit SHA and durable run transcript were omitted, that post-documentation rerun is **NOT independently verifiable** and must not be used as a pinned regression result.

## 4. Corpus evidence reported by the original submission

The original report records:

- 49 total fixtures;
- 41 executable fixtures;
- 8 evidence-only fixtures excluded from executable pass rates;
- 21/21 retained v0.1 baseline fixture objects unchanged;
- `CORPUS_VALIDATION: PASS`;
- `TOOL_BEHAVIOR_TEST: NOT_RUN` by the corpus validator.

These are reported results from the original submission. They do not establish that the corpus validator executes tool-behavior fixtures, and they have not been rerun during this correction pass.

## 5. Source evidence reported by the original submission

The original report records:

- manifest ID: `EU5VH-SOURCE-MANIFEST-001`;
- source commit: `f00d85d3c54c3f138d0034020319c7b53dc58815`;
- source tree SHA: `e773aec22190b5e53a95ce136fb4d01e1f630e1b`;
- 584/584 files, byte sizes and Git blob SHA-1 identities verified;
- total size: `22,075,727` bytes;
- 253,404 normal-key entries;
- 0 intra-file duplicate collisions;
- 0 cross-file duplicate collisions;
- 0 unclassified key lines;
- 0 unmatched open brackets;
- 2 unmatched close brackets.

These remain claims attributed to the original scanner run. Scanner metrics are lexical source-survey evidence, not game-parser or runtime conformance evidence.

## 6. Historical artifacts

The original report identifies these as historical artifacts:

- `documentation/technical-integrity/evidence/eu5_localization_source_scan_f00d85d.json`;
- `documentation/technical-integrity/EU5_LOCALIZATION_GRAMMAR_EVIDENCE.md`;
- `documentation/technical-integrity/test_cases_v0.2.json`;
- `documentation/technical-integrity/TEST_CORPUS_v0.2_PROPOSAL.md`.

They provide baseline provenance and review context. They do not replace fresh execution against a pinned repository commit.

## 7. Required post-correction verification

A person with a local checkout and the repository's required source snapshot must perform the following after the correction-pass commit is available:

```bash
git rev-parse HEAD
git status --porcelain=v1
python3 --version
python3 tests/test_correction_pass.py --json-out tests/correction_pass_negative_results.json
python3 tests/validate_corpus_v0_2.py
python3 tests/scan_grammar_evidence_v0_1.py
```

Before execution, record the exact HEAD SHA and working-tree state. After execution, record each exit code, full relevant output, environment and artifact hashes. The report must identify the exact tested commit SHA; a branch name, base SHA or pre-change SHA is insufficient.

The correction suite writes to `tests/correction_pass_negative_results.json`. Before preserving that generated output, confirm whether it is tracked and whether the command changes the working tree. Do not commit a changed historical evidence file as part of this documentation-only Commission.

## 8. Test layers and limitations

- The correction suite's 53 tests are distinct from corpus structural validation.
- The corpus validator does not execute tool-behavior fixtures.
- The scanner verifies a pinned source manifest and lexical survey; it does not validate arbitrary source-to-target key migration.
- No game executable/parser-runtime test is evidenced.
- No localization UI, in-game integration, or runtime display test is evidenced.
- The two unmatched closing brackets are lexical findings; they do not alone prove runtime parser failure.
- GitHub CI status is a separate evidence layer and must be recorded as NOT VERIFIED when no check result or workflow run exists.

## 9. Current disposition

**TEC-04 post-correction regression verification: NOT VERIFIED.**

The original submission contains a reported 53/53 test run and reported corpus/scanner passes on the initial baseline. The exact SHA for the claimed rerun after the original documentation changes is absent. This correction pass has not run the tests and therefore cannot supply the exact post-correction SHA or certify a fresh pass.

No result in this report authorizes source edits, localization production, integration, release, residual-risk acceptance, or a change to ORA dispositions.
