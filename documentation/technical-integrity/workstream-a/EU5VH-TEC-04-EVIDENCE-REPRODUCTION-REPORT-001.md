# EU5VH-TEC-04 — A3 Evidence Reproduction Report 001

- **Report ID:** EU5VH-TEC-04-EVIDENCE-REPRODUCTION-REPORT-001
- **Version:** 0.1
- **Status:** OWNER-REPORTED REPRODUCTION OBSERVATIONS RECORDED; AC-04 NOT VERIFIED / BLOCKED; AC-10 WAIVED BY PROJECT OWNER
- **Commission:** EU5VH-COMMISSION-WA-A3-EVIDENCE-REPRODUCTION-001 v0.1
- **Plan:** EU5VH-TEC-04-VERIFICATION-PLAN-001 v0.2
- **Prior evidence record:** EU5VH-TEC-04-EXECUTION-EVIDENCE-001 v0.1
- **Repository:** `NguyenTuong1605/EU5VH-revision`
- **Execution date:** 2027-01-01 (Project Owner-provided execution record)
- **Pinned target commit:** `f63d01396509b0e0a678cbb28c4c616cefa80549`
- **Pinned target tree:** `1cfe851653215bddc4e097b2bc20db82a79f8063`
- **Execution host:** GitHub Codespaces (Project Owner-provided terminal record)

## 1. Executive disposition

The three commands specified in Verification Plan v0.2 were reported executed on a clean detached checkout of the exact pinned target commit/tree. All three returned PASS / exit code 0 according to the Project Owner-provided terminal output.

This report distinguishes:
- historical executor-reported artifacts, which remain unavailable as original bytes;
- fresh reproduction results and the fresh JSON artifact, reported from the new Codespace;
- scanner manifest identity, which identifies a distinct source snapshot and must not be conflated with the pinned test checkout;
- lexical metrics, which do not establish EU5 game parser/runtime correctness.

**Overall:** The three-command execution outcomes are recorded as Project Owner-reported observations, but the complete primary transcript bytes have not been acquired and independently inspected. Accordingly, AC-04 is **NOT VERIFIED / BLOCKED**; this report does not establish an independently verified reproduction PASS. Commission AC-02 remains **NOT MET / BLOCKED — ORIGINAL ARTIFACT UNAVAILABLE**. AC-10 is **WAIVED BY PROJECT OWNER** under §12; AC-11 is **CLOSED — ACCEPTED WITH LIMITATIONS** under §13. This report-level disposition does not grant TEC-04 acceptance. TEC-04 final acceptance is not granted.

## 2. Authorization and scope

The Project Owner first approved the Commission establishment and subsequently explicitly authorized the three exact commands to proceed despite AC-02 remaining blocked because historical original artifacts were unavailable.

The execution was limited to:
1. `python3 tests/test_correction_pass.py --json-out /tmp/eu5vh-a3-0001-correction-pass.json`
2. `python3 tests/validate_corpus_v0_2.py`
3. `python3 tests/scan_grammar_evidence_v0_1.py`

No additional tests, source changes, test/fixture changes, workflow dispatches, parser/runtime tests, UI/in-game tests, or PR #23 lifecycle actions are included or claimed.

## 3. Target identity and environment

### 3.1 Pinned checkout

Project Owner-provided terminal records report:
- HEAD: `f63d01396509b0e0a678cbb28c4c616cefa80549`
- HEAD tree: `1cfe851653215bddc4e097b2bc20db82a79f8063`
- Detached checkout: confirmed in the supplied command output.
- Working tree: clean.
- Required JSON output path was absent before the first command; no-overwrite guard passed.
- Final HEAD/tree unchanged.
- Tracked diff checks passed; final working tree clean.

These execution-host observations are recorded from the Project Owner-provided terminal output; they were not independently re-run by the report author.

### 3.2 Environment

Project Owner-provided preflight:
- OS/host: GitHub Codespaces; Linux kernel 6.8.0-1073-azure, build string `#82~22.04.1-Ubuntu`, x86_64. The distribution release file was not supplied, so the exact Ubuntu release is NOT VERIFIED.
- Python: 3.14.2.
- Git: 2.56.0.
- Working directory: `/workspaces/EU5VH-revision`.
- Origin: `https://github.com/NguyenTuong1605/EU5VH-revision`.

No game build, parser/runtime assets, or UI/in-game environment were assessed as part of this bounded execution.

## 4. Command results

### 4.1 Correction regression suite

Command:
```bash
python3 tests/test_correction_pass.py --json-out /tmp/eu5vh-a3-0001-correction-pass.json
```

- **Reported disposition:** PASS
- **Reported exit code:** 0
- **Tests:** 53/53 passed.
- **Fresh JSON artifact path:** `/tmp/eu5vh-a3-0001-correction-pass.json`
- **Fresh JSON size:** 47,127 bytes.
- **Fresh JSON SHA-256:** `bdca04b599b764872ab396e589ab37ca488ea452880151b2324a84bcb11e0aac`.

The digest and size are supplied by the Project Owner. The artifact bytes were not transferred into this repository or independently re-hashed by the report author. The previously disclosed embedded `command` metadata discrepancy remains a historical comparison item; the fresh JSON content has not been independently inspected here to determine whether that discrepancy recurs.

### 4.2 Corpus validation

Command:
```bash
python3 tests/validate_corpus_v0_2.py
```

- **Reported disposition:** PASS
- **Reported exit code:** 0
- **Baseline comparison:** PASS, 21/21 fixture objects unchanged.
- **Corpus:** 49 fixtures; 41 executable-classified and 8 evidence-only.
- **Tool behavior:** `TOOL_BEHAVIOR_TEST: NOT_RUN`.

The 49-fixture corpus validation result is not a tool-behavior test pass. Category and expected-outcome coverage summaries were supplied in the terminal output; no inference beyond the validator's reported disposition is made.

### 4.3 Grammar evidence lexical scan

Command:
```bash
python3 tests/scan_grammar_evidence_v0_1.py
```

- **Scanner:** `EU5VH-TECH-SOURCE-SCAN-001` v0.1.
- **Reported disposition:** completed successfully; exit code 0.
- **Files:** 584.
- **Bytes:** 22,075,727.
- **Entries/key lines:** 253,404.
- **Manifest:** 584/584 paths; blob SHA-1 and sizes reported matching.
- **Encoding/line endings:** all 584 files reported with UTF-8 BOM and LF; 0 CRLF.
- **Token/format metrics:** 48,025 dollar placeholders; 542 escaped quotes; 8,388 format-closing markers; 14 format directives; 4,030 icons; 11,452 newline escapes.
- **Bracket metrics:** 123,742 matched pairs / fully balanced expressions; 0 unmatched opening brackets; 2 unmatched closing brackets; 0 unfinished expressions.
- **Classification/duplicates:** 0 unclassified key lines; 0 duplicate collisions intra-file and cross-file.

The scanner manifest identifies source commit `f00d85d3c54c3f138d0034020319c7b53dc58815` and source tree `e773aec22190b5e53a95ce136fb4d01e1f630e1b`. These are scanner-manifest source identities as reported. They are distinct from the pinned test checkout commit/tree in §3.1 and are not substituted for those identities.

#### Lexical finding

The scanner attributed two unmatched closing-bracket occurrences to:
`source/general_tooltips_l_english.yml`

For that file, the supplied summary reports:
- 863 matched pairs / fully balanced expressions;
- 0 unmatched opening brackets;
- 2 unmatched closing brackets;
- 0 unfinished expressions.

The terminal summary does not provide line numbers or the literal quoted-value text for the two occurrences. Their exact positions and surrounding strings therefore remain **NOT IDENTIFIED** from the evidence supplied.

These counts are lexical metrics over physical quoted value lines. The scanner does not interpret the inner bracket grammar. Exit code 0 means the scan completed; it does not prove parser/runtime/game correctness, nor does it classify the two closing brackets as confirmed game syntax defects.

## 5. Artifact provenance and historical comparison

### 5.1 Historical originals

The original historical artifacts remain unavailable as acquired original bytes:
- Historical JSON path previously reported: `/tmp/eu5vh-a3-0001-correction-pass.json`.
- Historical combined transcript path previously reported: `/tmp/1798805920550-copilot-tool-output-845-a690d99e-be93-4668-93b6-72ecaf463008.txt`.

Prior retrieval attempts did not obtain those original bytes from the original executor environment. The fresh Codespace JSON is a new reproduction artifact and cannot substitute for the historical JSON. The newly reported transcript path is also not, by itself, proof that the historical original transcript was acquired.

**A3-ER-AC-02: NOT MET / BLOCKED — ORIGINAL ARTIFACT UNAVAILABLE.**

### 5.2 Fresh transcript

The previously expected path `/tmp/1798805920550-copilot-tool-output-845-a690d99e-be93-4668-93b6-72ecaf463008.txt` was confirmed absent in the current execution environment.

The current reproduction scanner transcript was reported at:
`/tmp/1798807459466-copilot-tool-output-2581-168e4c39-0f18-4e6b-a1e8-256bd0b6f428.txt`

- Reported size: 346,300 bytes.
- Reported SHA-256: `49edda64870a83b2616decb853b2eadd9eb21d66cbc421913f012d073ff09e82`.

These metadata are Project Owner-reported; the transcript bytes have not been transferred or independently re-hashed by the report author. The file is classified as a **current reproduction scanner transcript**, not the historical original transcript. It does not satisfy AC-02.

### 5.3 Comparison

| Item | Historical record | Fresh reproduction | Disposition |
|---|---|---|---|
| Target commit/tree | Reported as pinned target | Same exact commit/tree reported | MATCH — owner-provided |
| Correction suite | 53/53 reported | 53/53 reported | MATCH — artifact bytes not compared |
| Corpus | 49 fixtures; 41 executable / 8 evidence-only | Same totals; 21/21 baseline unchanged | MATCH — output-level |
| Lexical scan | 584 files / 253,404 entries; two unmatched closing brackets previously recorded | 584 files / 253,404 entries; two unmatched closing brackets, attributed to same file | MATCH — summary-level |
| Historical JSON bytes | Not acquired | Fresh JSON SHA-256 recorded separately | AC-02 remains blocked |
| Transcript bytes | Historical original not acquired | Current reproduction scanner transcript reported at corrected path with size/hash metadata; bytes not independently acquired | AC-02 remains blocked |

The comparison is based on historical documentation and the newly supplied terminal results, not a byte-for-byte comparison of historical and fresh artifacts.

## 6. Acceptance criteria disposition

| Criterion | Disposition | Basis |
|---|---|---|
| AC-01 Target identity | OWNER-REPORTED — NOT INDEPENDENTLY VERIFIED | Exact commit/tree and checkout reported; primary execution evidence not independently verified |
| AC-02 Original artifact custody | NOT MET / BLOCKED | Historical original JSON and transcript bytes not acquired |
| AC-03 Environment provenance | OWNER-REPORTED — NOT INDEPENDENTLY VERIFIED | Codespaces OS, Python, Git and workdir supplied; host records not independently verified |
| AC-04 Exact command reproduction | NOT VERIFIED / BLOCKED | Three exact commands are reported executed, but complete primary transcript bytes and command/exit-code evidence have not been acquired and independently inspected |
| AC-05 No overwrite | OWNER-REPORTED — NOT INDEPENDENTLY VERIFIED | Prescribed path absence guard reported passed; primary execution evidence not independently verified |
| AC-06 Result comparison | PARTIAL | Summary-level comparison possible; historical original bytes unavailable |
| AC-07 Metadata discrepancy | PARTIAL / NOT RE-INSPECTED | Historical discrepancy retained; fresh JSON content and embedded command metadata have not been independently re-inspected |
| AC-08 Repository integrity | OWNER-REPORTED — NOT INDEPENDENTLY VERIFIED | Exact HEAD/tree unchanged; diff checks and clean state reported, but primary execution records not independently verified |
| AC-09 Evidence separation | PASS | Corpus behavior, lexical, CI, parser/runtime and UI layers distinguished |
| AC-10 Independent review | WAIVED BY PROJECT OWNER | Project Owner waiver approved 2027-01-01; the formal COMMENT review by `NguyenTuong1605` is retained as reference evidence only and is not represented as an independent review |
| AC-11 Owner disposition | ACCEPTED WITH LIMITATIONS — CLOSED | Project Owner accepted this report as a bounded evidence record only; no TEC-04 or downstream acceptance |

## 7. Layered verification disposition

| Layer | Disposition | Boundary |
|---|---|---|
| Correction regression suite | PASS — OWNER-REPORTED | 53/53 at pinned target |
| Corpus validation | PASS — OWNER-REPORTED | 49 fixtures; tool behavior NOT RUN |
| Grammar evidence lexical scan | PASS — OWNER-REPORTED, FINDINGS RETAINED | Two unmatched closing brackets; exact positions unavailable |
| Historical artifact custody | NOT MET / BLOCKED | Original bytes not acquired |
| GitHub CI | PENDING / BLOCKED | Not exercised by this Commission |
| EU5 parser/runtime | NOT TESTED / BLOCKED | No game parser/runtime execution |
| UI / in-game rendering | NOT TESTED / BLOCKED | No game UI execution |
| TEC-04 overall acceptance | NOT ESTABLISHED | AC-11 report disposition is complete, but AC-02/AC-04/AC-07 remain unresolved and TEC-04 acceptance is not granted |
| Workstream A / ORA acceptance | NOT ESTABLISHED | Outside this report's authority |
| Release authorization | NOT GRANTED | Outside scope |

## 8. Scope integrity

The supplied execution record reports no changes to the pinned checkout: final HEAD/tree unchanged, tracked diff checks passed and working tree clean. No evidence in this report authorizes source, test, fixture, workflow, settings, PR #23 lifecycle, parser/runtime/UI or release actions.

This report itself is a separate documentation deliverable on the A3 evidence-reproduction PR branch. It does not alter the pinned target commit or claim that the reproduction was performed at the report commit.

## 9. Required next decisions

1. AC-10 External Independent Review is waived by the Project Owner decision recorded in §12; no independent-review submission is claimed or implied.
2. AC-11 is closed by the Project Owner disposition recorded in §13; this does not grant TEC-04 acceptance.
3. If historical artifact custody is still required to meet AC-02, provide the original historical JSON and transcript bytes through an approved transfer path with size, SHA-256 and custody metadata. A fresh reproduction cannot satisfy AC-02.
4. Do not investigate or classify the two lexical closing-bracket findings as game syntax errors without a separately authorized, source-line-specific review or parser/runtime protocol.

---

**Reproduction:** OWNER-REPORTED COMPLETE — 3/3 COMMAND OUTCOMES REPORTED; AC-04 NOT VERIFIED / BLOCKED  
**AC-02:** NOT MET / BLOCKED — ORIGINAL ARTIFACT UNAVAILABLE  
**Internal consistency review:** COMMENT-ONLY REVIEW BY PR-AUTHOR IDENTITY; DOES NOT SATISFY AC-10  
**External Independent Review (AC-10):** WAIVED BY PROJECT OWNER  
**AC-11 Project Owner disposition:** ACCEPTED WITH LIMITATIONS — CLOSED  
**TEC-04 final acceptance:** NOT GRANTED


## 10. Artifact integrity verification pass — 2027-01-01

A read-only verification was subsequently reported from the Codespaces execution environment for the fresh JSON artifact:

| Field | Verified/reported value |
|---|---|
| Path | `/tmp/eu5vh-a3-0001-correction-pass.json` |
| File type | Regular file; JSON text data |
| Permissions | `-rw-r--rw-` |
| Size | 47,127 bytes |
| SHA-256 | `bdca04b599b764872ab396e589ab37ca488ea452880151b2324a84bcb11e0aac` |
| Modification time | `2027-01-01 12:40:59.799398570 +0000` |
| Comparison to previously reported metadata | MATCH |
| JSON parsing | NOT RUN |

The size and digest match the metadata previously reported for the fresh JSON artifact. The verification report also states that `git status --short` was empty, `git diff --check` passed, and HEAD/tree remained at the pinned target. No test, correction pass or scanner was run; no file was modified, replaced, moved or recreated.

**Interpretation:** MATCH establishes consistency of the currently present bytes with the expected size and SHA-256 in that execution environment. It does not establish historical provenance, custody, or identity with the historical original JSON. The verification was reported by the Project Owner; the artifact bytes have not been transferred into this report-author environment for independent re-hashing.

A subsequent three-command attempt stopped at preflight because the prescribed JSON output path already existed. All three commands were BLOCKED in that attempt; no artifact was overwritten and no new transcript was captured. This preflight stop does not invalidate the earlier reported three-command execution.

The corrected scanner transcript path and metadata in §5.2 are likewise a current reproduction artifact, not the historical original transcript. Its bytes have not been independently acquired or re-hashed here.

### Updated dispositions

- Artifact Integrity Verification Pass: **PASS WITH RECORDED LIMITATIONS**.
- Current fresh JSON integrity metadata: **MATCH**.
- Current reproduction scanner transcript metadata: **OWNER-REPORTED; BYTES NOT INDEPENDENTLY ACQUIRED**.
- Historical original artifact custody (A3-ER-AC-02): **NOT MET / BLOCKED — ORIGINAL ARTIFACT UNAVAILABLE**.
- External Independent Review and separate Project Owner disposition: **PENDING**.
- TEC-04 final acceptance, Workstream A / ORA acceptance and release authorization: **NOT GRANTED**.


## 11. Documentation Correction Pass — Round 4 — 2027-01-01

This section records the documentation corrections authorized by the Project Owner following the AI-assisted independent technical review of PR #31 at head `8d5fd35a0ca52d2c511b5877f1939cf8a00dee10`.

- AC-04 is reclassified as **NOT VERIFIED / BLOCKED** because the complete primary transcript bytes and command/exit-code evidence were not acquired and independently inspected. The reported command outcomes remain Project Owner-reported observations; they are not represented as independently verified results.
- AC-01, AC-03, AC-05 and AC-08 are classified **OWNER-REPORTED — NOT INDEPENDENTLY VERIFIED**.
- AC-07 remains **PARTIAL / NOT RE-INSPECTED**.
- AC-10 remains **NOT MET — EXTERNAL REVIEW PENDING**.
- AC-02 remains **NOT MET / BLOCKED — ORIGINAL ARTIFACT UNAVAILABLE**; AC-11 remains **PENDING**.
- The historical transcript path and the distinct current reproduction transcript path are kept separate. Current transcript metadata remain Project Owner-reported; its bytes have not been independently acquired or re-hashed.
- The command-level outcomes in Section 4 and layered observations in Section 7 remain explicitly attributed to Project Owner-provided records. This correction does not upgrade their evidence strength.

No source, test, fixture, workflow, execution artifact or PR lifecycle state was changed. No new test or scanner was run. No historical evidence was reconstructed or replaced. TEC-04 final acceptance remains NOT GRANTED.


## 12. Project Owner Decision — AC-10 Waiver — 2027-01-01

**Decision:** APPROVED — AC-10 WAIVED BY PROJECT OWNER.

The Project Owner explicitly approved waiver of the External Independent Review requirement for Commission `EU5VH-COMMISSION-WA-A3-EVIDENCE-REPRODUCTION-001` on 2027-01-01. This changes the criterion's disposition to WAIVED; it does not convert AC-10 to PASS and does not claim that an independent review took place.

- The GitHub review submitted through “Review changes → Submit review → Comment” by `NguyenTuong1605` is recorded as a formal COMMENT review and reference evidence only.
- The reviewer identity is not established as independent from PR author `TuongNguyen1605`; the review is not classified as External Independent Review.
- The Project Owner accepts the assurance limitation arising from proceeding without an independently authenticated external reviewer.
- AC-02 remains NOT MET / BLOCKED — ORIGINAL ARTIFACT UNAVAILABLE.
- AC-04 remains NOT VERIFIED / BLOCKED.
- AC-07 remains PARTIAL / NOT RE-INSPECTED.
- AC-11 remains PENDING separate Project Owner disposition.
- CI, parser/runtime, UI/in-game, TEC-04 final acceptance, Workstream A / ORA acceptance and release authorization remain unestablished or not granted.
- No PR lifecycle transition or merge is authorized by this waiver.

This decision supersedes the prior current-status statements in this report that described AC-10 / External Independent Review as pending. The Round 4 section is retained as an accurate historical record of the status at that time.


## 13. Project Owner Disposition — AC-11 — 2027-01-01

**Decision:** ACCEPTED WITH LIMITATIONS — EVIDENCE REPRODUCTION REPORT ONLY.

The Project Owner has reviewed this report and completes the separate owner-disposition step required by AC-11.

- **AC-11 disposition:** ACCEPTED WITH LIMITATIONS. The report is accepted as a bounded record of the reproduction attempt, owner-reported execution observations, artifact-integrity metadata and explicitly unresolved evidence gaps.
- The report's distinction between historical original artifacts and fresh reproduction artifacts is retained.
- **AC-02:** NOT MET / BLOCKED — ORIGINAL ARTIFACT UNAVAILABLE.
- **AC-04:** NOT VERIFIED / BLOCKED; owner-reported command outcomes are not upgraded to independently verified reproduction results.
- **AC-07:** PARTIAL / NOT RE-INSPECTED.
- **AC-10:** WAIVED BY PROJECT OWNER; not PASS, and no External Independent Review is claimed.
- This disposition does not accept TEC-04, establish full reproduction verification, waive AC-02/AC-04/AC-07, or grant CI, parser/runtime, UI/in-game, Workstream A / ORA or release acceptance.
- This disposition does not authorize PR #31 merge or any PR lifecycle transition. Merge requires a separate decision after applicable repository and governance checks.

**AC-11: CLOSED — PROJECT OWNER DISPOSITION RECORDED.** This decision supersedes earlier statements that AC-11 remained pending; those statements remain as historical records of the status before this decision.
