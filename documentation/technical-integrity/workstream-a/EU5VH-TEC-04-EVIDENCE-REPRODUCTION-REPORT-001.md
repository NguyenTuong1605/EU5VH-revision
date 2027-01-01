# EU5VH-TEC-04 — A3 Evidence Reproduction Report 001

- **Report ID:** EU5VH-TEC-04-EVIDENCE-REPRODUCTION-REPORT-001
- **Version:** 0.1
- **Status:** REPRODUCTION REPORTED COMPLETE — PASS WITH RECORDED LIMITATIONS; INTERNAL CONSISTENCY REVIEW PASS; EXTERNAL INDEPENDENT REVIEW PENDING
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

**Overall:** REPOSITORY-LEVEL REPRODUCTION PASS WITH RECORDED LIMITATIONS. Commission AC-02 remains **NOT MET / BLOCKED — ORIGINAL ARTIFACT UNAVAILABLE**. Independent Review and Project Owner disposition remain pending. TEC-04 final acceptance is not granted.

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
- **Fresh JSON SHA-256:** `bdca04f599b764872ab396e589ab37ca488ea452880151b2324a84bcb11e0aac`.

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

The Project Owner reports that the full terminal transcript is present at:
`/tmp/1798805920550-copilot-tool-output-845-a690d99e-be93-4668-93b6-72ecaf463008.txt`

**Path-identity ambiguity:** this is the exact same pathname previously recorded for the historical executor transcript. The current statement that a full transcript is present at that path does not, by itself, establish whether the bytes are the original historical transcript, a newly generated Codespaces transcript saved under the same name, or a copied file. No host/session provenance, byte size or SHA-256 for the currently present file was supplied, and the bytes were not independently acquired or inspected. Therefore the file cannot yet be assigned to either evidence period or used to satisfy AC-02.

### 5.3 Comparison

| Item | Historical record | Fresh reproduction | Disposition |
|---|---|---|---|
| Target commit/tree | Reported as pinned target | Same exact commit/tree reported | MATCH — owner-provided |
| Correction suite | 53/53 reported | 53/53 reported | MATCH — artifact bytes not compared |
| Corpus | 49 fixtures; 41 executable / 8 evidence-only | Same totals; 21/21 baseline unchanged | MATCH — output-level |
| Lexical scan | 584 files / 253,404 entries; two unmatched closing brackets previously recorded | 584 files / 253,404 entries; two unmatched closing brackets, attributed to same file | MATCH — summary-level |
| Historical JSON bytes | Not acquired | Fresh JSON SHA-256 recorded separately | AC-02 remains blocked |
| Transcript bytes | Historical original not acquired | Same pathname is now reported present; period/custody ambiguous and hash not recorded | AC-02 remains blocked |

The comparison is based on historical documentation and the newly supplied terminal results, not a byte-for-byte comparison of historical and fresh artifacts.

## 6. Acceptance criteria disposition

| Criterion | Disposition | Basis |
|---|---|---|
| AC-01 Target identity | PASS — OWNER-REPORTED | Exact commit/tree and checkout reported |
| AC-02 Original artifact custody | NOT MET / BLOCKED | Historical original JSON and transcript bytes not acquired |
| AC-03 Environment provenance | PASS — OWNER-REPORTED | Codespaces OS, Python, Git, workdir supplied |
| AC-04 Exact command reproduction | PASS — OWNER-REPORTED WITH TRANSCRIPT QUALIFICATION | Three exact commands reported executed; complete transcript bytes not inspected here |
| AC-05 No overwrite | PASS — OWNER-REPORTED | Prescribed path absence guard reported passed |
| AC-06 Result comparison | PARTIAL | Summary-level comparison possible; historical original bytes unavailable |
| AC-07 Metadata discrepancy | PARTIAL / NOT RE-INSPECTED | Historical discrepancy retained; fresh JSON content not independently inspected |
| AC-08 Repository integrity | PASS — OWNER-REPORTED | Exact HEAD/tree unchanged; diff checks and clean state reported |
| AC-09 Evidence separation | PASS | Corpus behavior, lexical, CI, parser/runtime and UI layers distinguished |
| AC-10 Independent review | PARTIAL — EXTERNAL REVIEW PENDING | Comment-only consistency review was submitted by the connected PR-author identity; a genuinely independent reviewer is still required |
| AC-11 Owner disposition | PENDING | Separate Project Owner disposition required |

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
| TEC-04 overall acceptance | NOT ESTABLISHED | Separate evidence and Project Owner disposition required |
| Workstream A / ORA acceptance | NOT ESTABLISHED | Outside this report's authority |
| Release authorization | NOT GRANTED | Outside scope |

## 8. Scope integrity

The supplied execution record reports no changes to the pinned checkout: final HEAD/tree unchanged, tracked diff checks passed and working tree clean. No evidence in this report authorizes source, test, fixture, workflow, settings, PR #23 lifecycle, parser/runtime/UI or release actions.

This report itself is a separate documentation deliverable on the A3 evidence-reproduction PR branch. It does not alter the pinned target commit or claim that the reproduction was performed at the report commit.

## 9. Required next decisions

1. External Independent Review of this report and its evidence boundaries. The comment-only review by the connected PR-author identity is an internal consistency check and does not satisfy the independent-review gate.
2. Project Owner disposition after review.
3. If historical artifact custody is still required to meet AC-02, provide the original historical JSON and transcript bytes through an approved transfer path with size, SHA-256 and custody metadata. A fresh reproduction cannot satisfy AC-02.
4. Do not investigate or classify the two lexical closing-bracket findings as game syntax errors without a separately authorized, source-line-specific review or parser/runtime protocol.

---

**Reproduction:** REPORTED COMPLETE — 3/3 COMMANDS PASS WITH RECORDED LIMITATIONS  
**AC-02:** NOT MET / BLOCKED — ORIGINAL ARTIFACT UNAVAILABLE  
**Internal consistency review:** PASS WITH RECORDED LIMITATIONS (comment-only; PR-author identity)  
**External Independent Review:** PENDING  
**Project Owner disposition:** PENDING  
**TEC-04 final acceptance:** NOT GRANTED
