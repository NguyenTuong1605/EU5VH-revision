# EU5VH-COMMISSION-WA-A3-EVIDENCE-REPRODUCTION-001 — A3 Execution Evidence Integrity and Reproduction

- **Commission ID:** EU5VH-COMMISSION-WA-A3-EVIDENCE-REPRODUCTION-001
- **Version:** 0.1
- **Status:** APPROVED — COMMISSIONED
- **Date prepared:** 2027-01-01
- **Commission authority:** Project Owner (Commission establishment APPROVED; limited execution authorization APPROVED on 2027-01-01)
- **Parent Commission:** EU5VH-COMMISSION-WA-A3-001 v0.1
- **Related plan:** EU5VH-TEC-04-VERIFICATION-PLAN-001 v0.2
- **Related evidence:** EU5VH-TEC-04-EXECUTION-EVIDENCE-001 v0.1
- **Workstream:** A — Technical Readiness
- **Criterion:** TEC-04
- **Repository:** `NguyenTuong1605/EU5VH-revision`
- **Evidence PR:** [#23](https://github.com/NguyenTuong1605/EU5VH-revision/pull/23)
- **Pinned execution target commit:** `f63d01396509b0e0a678cbb28c4c616cefa80549`
- **Pinned execution target tree:** `1cfe851653215bddc4e097b2bc20db82a79f8063`
- **Evidence-documentation commit:** `102444d3a0650299ef06538dc079e72f8a80c9a1`

## 1. Purpose

Improve the integrity and reproducibility of the A3 repository-level execution evidence by independently obtaining the reported primary artifacts, recording cryptographic digests, and reproducing only the three commands already authorized by the bounded A3 execution decision and listed in Verification Plan v0.2.

This is an evidence-integrity pass. It does not expand the technical verification layers and does not convert repository-level results into parser/runtime, UI/in-game or CI evidence.

## 2. Authorization status and scope

**Commission status: APPROVED — COMMISSIONED. Execution authorization: APPROVED — LIMITED EXECUTION (Project Owner approval recorded 2027-01-01).** The Project Owner explicitly authorized the three exact commands in Verification Plan v0.2 to proceed despite AC-02 remaining NOT MET / BLOCKED because the historical original artifacts were unavailable. This authorization did not waive AC-02, permit substitution of fresh artifacts for historical originals, or expand the command scope.

Under the Project Owner's approved limited execution authorization, the authorized work was limited to:

1. Re-fetch the exact A3 Verification Plan v0.2, Execution Evidence Record v0.1, PR #23 state and all relevant source/target identities. Record the actual PR head and base at execution start.
2. Obtain the original execution transcript and JSON report from the executor's original environment using an approved, read-only transfer method. Preserve original bytes; do not reconstruct or edit them.
3. Record for each acquired artifact its original path, transfer method, byte size, SHA-256 digest, acquisition timestamp and custodian. If original bytes cannot be obtained, mark them UNAVAILABLE; do not treat a filename, reported byte count or copied excerpt as artifact verification.
4. Independently verify that the target commit and tree identities are exactly:
   - commit: `f63d01396509b0e0a678cbb28c4c616cefa80549`;
   - tree: `1cfe851653215bddc4e097b2bc20db82a79f8063`.
5. On a clean detached checkout of that exact commit/tree, record OS, Python, Git, working directory, clean/dirty state before and after, and the availability of required repository objects.
6. Reproduce only these three commands, separately and without modification, as listed in Verification Plan v0.2:
   - `python3 tests/test_correction_pass.py --json-out /tmp/eu5vh-a3-0001-correction-pass.json`
   - `python3 tests/validate_corpus_v0_2.py`
   - `python3 tests/scan_grammar_evidence_v0_1.py`
7. Before the first command, verify that `/tmp/eu5vh-a3-0001-correction-pass.json` does not exist. Never overwrite an existing artifact. If the path exists, stop and return for a separately approved plan correction; do not silently select a different output path.
8. Capture exact command lines, exit codes, complete stdout/stderr, generated artifacts and SHA-256 digests. Preserve the JSON report's embedded command metadata discrepancy as an explicit comparison point; do not edit the report to make it agree.
9. Compare independently reproduced results with the executor-reported outcomes in Execution Evidence Record v0.1. Explain any discrepancy without rewriting historical evidence or attributing new results to the old execution.
10. Inspect the final checkout state and verify that no tracked or untracked repository changes remain attributable to the reproduction, except external evidence artifacts explicitly listed in the report.
11. Produce a reproduction report and submit it for Independent Review and a separate Project Owner disposition.

## 3. Evidence integrity protocol

### 3.1 Original artifacts

The prior execution report identifies:
- JSON report: `/tmp/eu5vh-a3-0001-correction-pass.json`, reported size 47,127 bytes;
- combined transcript: `/tmp/1798805920550-copilot-tool-output-845-a690d99e-be93-4668-93b6-72ecaf463008.txt`.

These paths and the reported size are discovery leads only. They do not establish that the original bytes are currently accessible or authentic. The executor must provide the original files from the original execution environment, or the report must state that they could not be acquired.

### 3.2 Reproduction environment

Use a clean detached checkout at the exact target commit and verify the exact Git tree before executing commands. Record environment details from the actual host; do not inherit the earlier executor's environment report as if it described the new host.

The reproduction must not change source files, tests, fixtures, plans, workflows, repository settings or Git history. Generated outputs must remain outside the repository.

### 3.3 Result comparison

Compare:
- command identity and ordering;
- exit code;
- test/fixture/file/entry counts reported by each command;
- relevant warnings and lexical findings;
- JSON output content and embedded metadata;
- complete transcript integrity;
- final repository state.

A matching result is a reproduced result for the exact target commit/tree only. It does not independently prove game parser/runtime or UI behavior.

## 4. Acceptance criteria

- **A3-ER-AC-01 — Target identity:** Exact commit and tree are independently verified before execution.
- **A3-ER-AC-02 — Original artifact custody:** PASS only if the original transcript and JSON report bytes are acquired and their original paths, transfer method, byte sizes, SHA-256 digests, acquisition timestamps and custody are recorded. If either original artifact cannot be acquired, AC-02 is NOT MET / BLOCKED — ORIGINAL ARTIFACT UNAVAILABLE. Record retrieval attempts and limitations; an UNAVAILABLE declaration is not a PASS.
- **A3-ER-AC-03 — Environment provenance:** Actual reproduction host and clean detached checkout state are recorded.
- **A3-ER-AC-04 — Exact command reproduction:** Only the three commands listed in Section 2 are run, with complete output and exit-code evidence.
- **A3-ER-AC-05 — No overwrite:** The prescribed JSON output path is confirmed absent before execution; an existing path is a STOP condition.
- **A3-ER-AC-06 — Result comparison:** Reproduced results are compared with, but never substituted for, the historical executor-reported results.
- **A3-ER-AC-07 — Metadata discrepancy:** The previously disclosed embedded command-path discrepancy is explicitly checked and retained as observed.
- **A3-ER-AC-08 — Repository integrity:** No source, test, fixture, plan, workflow, settings or history changes are introduced; final checkout cleanliness is recorded.
- **A3-ER-AC-09 — Evidence separation:** Repository tests, corpus validation, lexical scanner, CI, parser/runtime and UI/in-game retain distinct dispositions.
- **A3-ER-AC-10 — Independent review:** The reproduction report and primary evidence receive a documented Independent Review.
- **A3-ER-AC-11 — Owner disposition:** Results are submitted for separate Project Owner acceptance; the executor does not self-dispose TEC-04.

## 5. Deliverables

1. Original JSON report and transcript, if retrievable, preserved without modification.
2. Artifact integrity manifest containing original path, acquisition method, byte size, SHA-256 and custody details.
3. Reproduction environment and exact target commit/tree record.
4. Fresh transcript for the three authorized commands.
5. Fresh JSON report and its SHA-256, if the prescribed output path is available.
6. Comparison matrix mapping historical executor-reported results to independently reproduced results.
7. A3 Evidence Reproduction Report with discrepancies, blockers and scope-integrity findings.
8. Independent Review record and separate Project Owner disposition.

## 6. Explicit exclusions

- Any command or test beyond the three exact commands in Section 2.
- Changing command arguments, test selection, fixture contents or output destination without a separately approved plan revision.
- Source code, test, fixture, helper script, schema, manifest, localization `.yml`, glossary or production artifact changes.
- CI workflow dispatch, workflow-definition changes, repository settings, permissions, branch protection or rulesets.
- Parser/runtime, game installation, UI/in-game or proprietary asset testing.
- New test harnesses, helper scripts or fixtures.
- Rewriting historical reports, transcripts, comments, review records or artifact claims.
- PR #23 Ready/Draft/merge/close transitions or any other PR lifecycle change.
- TEC-04 final acceptance, Workstream A / ORA acceptance, residual-risk acceptance or release authorization.

## 7. Stop conditions

Stop and report without improvising if:

1. The pinned commit or tree cannot be verified exactly.
2. A clean detached checkout cannot be established.
3. The original artifacts cannot be obtained; record AC-02 as NOT MET / BLOCKED and record the retrieval attempts. The three-command reproduction may proceed only if the Project Owner's separate execution approval explicitly permits proceeding with the historical originals unavailable. Fresh reproduction artifacts must remain separately identified and must never substitute for, or be attributed as, the historical original artifacts.
4. The prescribed JSON output path already exists.
5. Any command requires a source/test/fixture modification or additional dependency/configuration change outside the approved scope.
6. Any command fails, hangs, produces unexpected side effects or modifies repository content; preserve outputs and do not attempt an unapproved repair.
7. The PR head or evidence baseline changes in a way that makes the report's references ambiguous.
8. A result cannot be independently verified from primary output; classify it NOT VERIFIED rather than infer success.

Any scope expansion requires a separate Project Owner decision and, where needed, a new Commission or plan revision.

## 8. Reporting and decision boundaries

The Project Owner granted explicit limited execution approval on 2027-01-01. That authorization covers only the bounded artifact-integrity and three-command reproduction work described above; it does not waive AC-02 or expand any other scope.

A reproduction PASS does not:
- certify parser/runtime or UI/in-game behavior;
- establish CI PASS or replace missing exact-SHA CI evidence;
- erase the prior JSON metadata discrepancy or lexical findings;
- grant TEC-04 final acceptance;
- grant Workstream A / ORA acceptance;
- authorize PR #23 merge, release or residual-risk acceptance.

CI remains **PENDING / BLOCKED** until supported exact-SHA CI evidence is independently established. Parser/runtime and UI/in-game remain **PENDING / BLOCKED** until valid game build/assets and bounded protocols are available.

## 9. Authorization record

- **Approval to establish Commission:** APPROVED by Project Owner on 2027-01-01.
- **Commission status:** APPROVED — COMMISSIONED.
- **Approval to execute Commission:** APPROVED — LIMITED EXECUTION by Project Owner on 2027-01-01, including explicit permission to proceed while AC-02 remained blocked.
- **Artifact-custody criterion:** AC-02 remains NOT MET / BLOCKED — ORIGINAL ARTIFACT UNAVAILABLE; fresh artifacts do not satisfy it.
- **Execution status:** Three-command reproduction reported complete; see Evidence Reproduction Report v0.1. Independent Review and Project Owner disposition remain pending.
- **Repository changes:** None authorized under this Commission.
- **PR #23 lifecycle changes:** None authorized.

---

**Commission status:** APPROVED — COMMISSIONED  
**Execution authorization:** APPROVED — LIMITED EXECUTION; three commands reported complete  
**TEC-04 final acceptance:** NOT GRANTED  
**Workstream A / ORA acceptance:** NOT GRANTED


## 10. Execution and evidence-reproduction record — 2027-01-01

The Project Owner authorized the three exact Verification Plan v0.2 commands to proceed despite the historical original artifacts remaining unavailable. The new Codespaces execution record reports:
- Exact target commit `f63d01396509b0e0a678cbb28c4c616cefa80549` and tree `1cfe851653215bddc4e097b2bc20db82a79f8063`.
- Correction regression suite: PASS, 53/53.
- Corpus validation: PASS, 49 fixtures (41 executable-classified, 8 evidence-only); `TOOL_BEHAVIOR_TEST: NOT_RUN`.
- Grammar lexical scan: exit code 0; 584 files, 253,404 entries; 2 unmatched closing brackets attributed to `source/general_tooltips_l_english.yml`, with no exact line/text location supplied.
- Fresh JSON artifact: 47,127 bytes; SHA-256 `bdca04b599b764872ab396e589ab37ca488ea452880151b2324a84bcb11e0aac`.
- Final target HEAD/tree unchanged and working tree/diff checks reported clean.
- The previously expected transcript path `/tmp/1798805920550-copilot-tool-output-845-a690d99e-be93-4668-93b6-72ecaf463008.txt` was subsequently confirmed absent in the current execution environment. The current reproduction scanner transcript was reported at `/tmp/1798807459466-copilot-tool-output-2581-168e4c39-0f18-4e6b-a1e8-256bd0b6f428.txt`, size 346,300 bytes, SHA-256 `49edda64870a83b2616decb853b2eadd9eb21d66cbc421913f012d073ff09e82`. These are Project Owner-reported metadata; the bytes have not been transferred or independently re-hashed here. This is classified as a current reproduction scanner transcript, not the historical original transcript, and does not satisfy AC-02.

These are Project Owner-provided execution observations. The scanner manifest separately identifies source commit `f00d85d3c54c3f138d0034020319c7b53dc58815` and tree `e773aec22190b5e53a95ce136fb4d01e1f630e1b`; those scanner-source identities are not the pinned test checkout identity.

**Deliverable:** [EU5VH-TEC-04 Evidence Reproduction Report v0.1](../technical-integrity/workstream-a/EU5VH-TEC-04-EVIDENCE-REPRODUCTION-REPORT-001.md).

**AC-02:** NOT MET / BLOCKED — ORIGINAL ARTIFACT UNAVAILABLE. The fresh JSON artifact does not replace the historical original JSON. The current reproduction transcript path is distinct from the previously recorded historical transcript path. The historical path `/tmp/1798805920550-copilot-tool-output-845-a690d99e-be93-4668-93b6-72ecaf463008.txt` was reported absent; the current reproduction transcript is `/tmp/1798807459466-copilot-tool-output-2581-168e4c39-0f18-4e6b-a1e8-256bd0b6f428.txt`. The current transcript's size and SHA-256 are Project Owner-reported, and its bytes have not been independently acquired or re-hashed. It is not the historical original and does not satisfy AC-02. The reproduction report has received a comment-only internal consistency review from the connected PR-author identity (PASS WITH RECORDED LIMITATIONS); this does not satisfy the independent-review gate. External Independent Review and Project Owner disposition remain pending.

No PR #23 lifecycle change, source/test/fixture/workflow change, CI dispatch, parser/runtime/UI execution, TEC-04 final acceptance, Workstream A / ORA acceptance or release authorization is made by this record.


## 11. Artifact Integrity Verification Pass — 2027-01-01

A subsequent read-only integrity check was performed in the Codespaces execution environment against the existing fresh JSON artifact:

- Path: `/tmp/eu5vh-a3-0001-correction-pass.json`
- File type: regular file; JSON text data.
- Reported permissions: `-rw-r--rw-`.
- Actual size reported by `stat` / `wc -c`: 47,127 bytes.
- Actual SHA-256 reported by `sha256sum`: `bdca04b599b764872ab396e589ab37ca488ea452880151b2324a84bcb11e0aac`.
- Modification time: `2027-01-01 12:40:59.799398570 +0000`.
- Comparison with the previously recorded expected size and digest: MATCH.
- JSON parsing: NOT RUN.
- Git status, `git diff --check`, HEAD and tree checks: PASS; no repository changes.
- No tests, correction pass or scanner were run during this integrity pass; no artifact was changed, moved or recreated.

The MATCH result establishes byte-level consistency with the previously reported metadata in the execution environment. It does not establish original historical provenance, transfer custody, or that this fresh JSON is the historical original. The previous preflight attempt stopped because this output path already existed; none of the three commands ran during that attempt.

**AC-02 remains NOT MET / BLOCKED — ORIGINAL ARTIFACT UNAVAILABLE.** The current reproduction scanner transcript metadata recorded in §10 is not the historical original transcript. The historical original JSON and transcript bytes have not been acquired with the required provenance and custody.

This verification record does not change the scope or acceptance boundaries of the Commission. CI, parser/runtime, UI/in-game, TEC-04 final acceptance, Workstream A / ORA acceptance and release remain outside the result established here.


## 12. Documentation Correction Pass — Round 4 — 2027-01-01

This section records the documentation corrections authorized by the Project Owner after the AI-assisted independent technical review of PR #31 at head `8d5fd35a0ca52d2c511b5877f1939cf8a00dee10`.

- Commission header now distinguishes approval to establish the Commission from the separately granted limited execution authorization.
- Section 8 records that limited execution authorization was granted on 2027-01-01 and preserves its bounded scope.
- Section 10 distinguishes the unavailable historical transcript path from the separately reported current reproduction transcript path. No identity or custody equivalence is asserted.
- No execution evidence, historical artifact, test result, source file, test file, workflow, PR lifecycle state or acceptance decision was changed by this documentation pass.

**Round 4 scope:** documentation-only correction. **TEC-04 final acceptance:** NOT GRANTED.


## 13. Project Owner Decision — AC-10 Waiver — 2027-01-01

**Decision:** APPROVED — AC-10 WAIVED BY PROJECT OWNER.

The Project Owner explicitly approved waiver of the External Independent Review requirement for this Commission on 2027-01-01. This is a waiver of the acceptance requirement, not a finding that an independent review occurred and not a PASS disposition.

- **AC-10 disposition:** WAIVED BY PROJECT OWNER.
- **Review evidence:** The GitHub review submitted through “Review changes → Submit review → Comment” by `NguyenTuong1605` is retained as a formal COMMENT review and reference evidence only. It is not represented as an External Independent Review. Reviewer independence from PR author `TuongNguyen1605` has not been established.
- **Rationale and accepted limitation:** The Project Owner elected to proceed without obtaining an independently authenticated external reviewer and accepted the resulting assurance limitation for this Commission.
- **No evidence upgrade:** This waiver does not validate or upgrade any execution artifact, transcript, command result, custody claim or technical acceptance criterion.
- **Unaffected criteria:** AC-02 remains NOT MET / BLOCKED — ORIGINAL ARTIFACT UNAVAILABLE; AC-04 remains NOT VERIFIED / BLOCKED; AC-07 remains PARTIAL / NOT RE-INSPECTED; AC-11 remains subject to separate Project Owner disposition.
- **Acceptance boundaries:** TEC-04 final acceptance, Workstream A / ORA acceptance, CI, parser/runtime, UI/in-game and release acceptance are not granted by this waiver.
- **PR lifecycle:** No merge, close, ready-for-review or other PR lifecycle transition is authorized by this decision.

This decision supersedes prior statements in this Commission that AC-10 or external review remained pending as a condition for this Commission's review gate. Historical records of the earlier pending state are retained as contemporaneous records and are not rewritten.


## 14. Project Owner Disposition — AC-11 — 2027-01-01

**Decision:** ACCEPTED WITH LIMITATIONS — EVIDENCE REPRODUCTION REPORT ONLY.

The Project Owner has reviewed the A3 Evidence Reproduction Report and its recorded limitations and hereby completes the separate owner-disposition step required by AC-11.

- **AC-11 disposition:** ACCEPTED WITH LIMITATIONS — the report is accepted as a record of the bounded reproduction attempt, owner-reported execution observations, artifact-integrity metadata and explicitly unresolved evidence gaps.
- **Basis:** The report preserves the distinction between historical originals and fresh reproduction artifacts; identifies the unavailable historical artifact custody; does not overstate command-level verification; and keeps repository-level checks separate from CI, parser/runtime and UI/in-game verification.
- **AC-02:** NOT MET / BLOCKED — ORIGINAL ARTIFACT UNAVAILABLE.
- **AC-04:** NOT VERIFIED / BLOCKED. The reported command outcomes are not upgraded to independently verified reproduction results.
- **AC-07:** PARTIAL / NOT RE-INSPECTED.
- **AC-10:** WAIVED BY PROJECT OWNER under §13; it is not PASS and no External Independent Review is claimed.
- **Acceptance boundary:** This disposition accepts the report as a bounded evidence record only. It does not accept TEC-04, certify the reproduction as fully verified, waive AC-02/AC-04/AC-07, or grant Workstream A / ORA, CI, parser/runtime, UI/in-game or release acceptance.
- **Merge boundary:** This AC-11 disposition is not authorization to merge PR #31. PR lifecycle and merge require a separate decision after applicable repository and governance checks.

**AC-11 is now CLOSED by Project Owner disposition.** The disposition supersedes earlier statements that AC-11 remained pending; those statements are retained as historical records of the status before this decision.
