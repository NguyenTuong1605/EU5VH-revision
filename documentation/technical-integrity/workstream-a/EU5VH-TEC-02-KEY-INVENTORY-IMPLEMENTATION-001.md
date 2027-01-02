# EU5VH-TEC-02 — Key Inventory Implementation Record

- **Document ID:** EU5VH-TEC-02-KEY-INVENTORY-IMPLEMENTATION-001
- **Version:** 0.3
- **Status:** APPROVED — IMPLEMENTATION CANDIDATE ACCEPTED WITH RECORDED CLI COVERAGE LIMITATION
- **Commission:** EU5VH-COMMISSION-WA-A2-001 v0.1
- **Implementation branch:** commission/wa-a2-key-inventory
- **Baseline:** f63d01396509b0e0a678cbb28c4c616cefa80549
- **Date:** 2027-01-01

## 1. Files introduced

- tools/eu5vh_key_inventory.py — standard-library Python CLI for commit-pinned Git tree inventory, lexical key extraction, comparison and report validation.
- tests/test_key_inventory.py — isolated unittest suite using temporary synthetic Git repositories.
- schemas/key-inventory-v0.1.schema.json — inventory JSON Schema.
- schemas/key-drift-report-v0.1.schema.json — comparison report JSON Schema.
- documentation/technical-integrity/workstream-a/EU5VH-TEC-02-KEY-INVENTORY-DESIGN.md — design baseline and bounded grammar.

## 2. Implemented candidate behavior

- Resolves immutable full commit and tree identities.
- Reads tracked .yml blobs from Git objects; does not check out commits or read working-tree file content.
- Uses NUL-delimited Git tree output and rejects paths that cannot be represented as UTF-8.
- Preserves key case, optional numeric version marker, duplicate occurrences, occurrence order, line ranges, raw values and value digests.
- Handles escaped quotes and bounded multiline quoted values; preserves physical line endings within multiline values.
- Fails closed on malformed key-like records, unrecognized non-comment lines, unterminated values, invalid UTF-8 and trailing syntax.
- Requires explicit one-to-one source-to-target path mapping.
- Compares source key occurrences per file/path; reports source lexical value changes separately from target key coverage.
- Does not compare translated target values for semantic equivalence.
- Refuses to overwrite output files.
- Provides structural/semantic inventory checks and a report validation command.
- Inventory file rows record `parse_status`, `parse_errors`, and `unresolved_records`.
- `validate_inventory()` requires all three fields, requires `parse_status == "PASS"`, and rejects non-empty `parse_errors` or `unresolved_records`. The current implementation fails closed and has no partial-inventory mode.
- Drift reports record explicit operator-supplied path-map provenance.
- Report validation can be run with underlying inventories and then independently recomputes classification truth.

## 3. Regression coverage

The test module covers:
- key spelling, case, version markers, duplicate occurrences and protected token preservation;
- multiline values and line ranges;
- escaped quote handling;
- malformed key-like records and unterminated values;
- invalid UTF-8;
- reading the pinned Git blob rather than mutable working-tree content;
- source/target comparison and missing-key reporting;
- many-to-one path-map rejection;
- cross-file duplicate preservation and existing-output overwrite refusal;
- semantic report-validator rejection of inconsistent counts, classification truth, and row shapes;
- strict inventory parse-contract rejection for missing/null fields and PASS-with-errors/unresolved states;
- explicit comment counting through a real comment fixture;
- complete inventory schema/CLI contract rejection for missing required fields, invalid types, boolean-as-integer, and unexpected properties.

### Historical validation evidence — preserved

The earlier validation at code/test SHA `0d9f7c7797134cb119f183b5cd3d5f089f15b0a8` remains historical and is not substituted for the later correction validation:
- Python syntax compilation: PASS, exit code 0.
- A2 unittest suite: PASS, 14 tests, 0 failures, 0 errors, exit code 0.
- Historical correction suite: PASS, 53 tests, 0 failures, 0 errors, exit code 0.
- Corpus validation: PASS, 49 fixtures (41 executable, 8 evidence-only), exit code 0.
- Grammar evidence scanner: PASS, exit code 0.
- Representative inventory and drift-report artifacts validated against JSON Schema Draft 2020-12 using jsonschema 4.26.0.
- The corpus validator reported `TOOL_BEHAVIOR_TEST: NOT_RUN`; this was not treated as an A2 behavior-test execution.
- The earlier environment was Python 3.14.2 on Linux 6.8.0-1073-azure x86_64.

### Follow-up correction commits

Following review comments 8276163025 and 8276339884:
- Validator implementation commit: `28407b2566d36e1872da9f077a9e3962402bb86e`.
- Regression test commit / exact code-and-test commit validated by the new run: `6576bfc89a1dec67f42bf0d97797bc43d3a895fa`.
- Implementation-record-only commit before this documentation correction: `5891c8b141452a402b44bd0e5737652bf2259928`.

The correction enforces the complete `key-inventory-v0.1.schema.json` contract in the CLI validator:
- All top-level required fields, types, non-empty constraints, and `additionalProperties:false` are enforced.
- Snapshot required fields, SHA formats, and closed-object shape are enforced.
- File-row required fields, types, and closed-object shape are enforced.
- Record required fields, types, integer bounds, version-marker nullability, digest format/content, and closed-object shape are enforced.
- Boolean values are rejected where JSON Schema requires integers.
- The strict PASS-only parse-state contract remains in force.

Negative regression cases cover missing `tool_version`, `requested_root`, file mode, `size_bytes`, `stats`, and record `version_marker`; representative wrong types; boolean-as-integer rejection; and unexpected properties.

### Revalidation evidence — workflow run #1

The new correction was executed through GitHub Actions against the exact detached code/test commit:
- Workflow run ID: `53108800423`.
- Workflow: `.github/workflows/a2-pinned-verification.yml`.
- Runner branch: `verification/a2-actions-runner`.
- Runner setup commit: `7f34fab984bc796264dc93cb6c8ac4fc6cc89976`.
- Checked-out commit: `6576bfc89a1dec67f42bf0d97797bc43d3a895fa`.
- Expected SHA matched actual checked-out SHA.
- Environment: Ubuntu 24.04.5; Python 3.14.2; jsonschema 4.26.0.
- Python syntax compilation: PASS, exit code 0.
- A2 unittest suite: PASS, 15/15, exit code 0.
- Historical Correction Suite: PASS, 53/53, exit code 0.
- Corpus validation: PASS, 49 fixtures (41 executable, 8 evidence-only), exit code 0.
- Grammar evidence scanner: PASS, exit code 0.
- JSON Schema Draft 2020-12 validation: PASS for 3 inventory artifacts and 1 drift report, exit code 0.
- Overall workflow exit code: 0.
- Workflow artifact ID: `18389472400`; 17 files; 30-day retention; stated expiry 2027-01-31.
- Artifact SHA-256: `bff0268c64d673a5fcb0f88291b7537acd3787914be49c6f0bef3a9bc9c4af5b`.

The workflow is read-only against repository content (`contents: read`) and uses temporary synthetic Git repositories for schema/CLI exercises. It did not perform an A1 production inventory or modify localization/source data. The corpus validator's `TOOL_BEHAVIOR_TEST: NOT_RUN` remains an explicit corpus-validator status; A2 behavior was exercised by the dedicated 15-test suite and synthetic-Git workflow steps.

**CLI coverage limitation:** The workflow exercises inventory and compare CLI paths, and the unit suite exercises report validation logic. The `validate-report` CLI subcommand was not separately invoked as a standalone workflow smoke command. This is recorded as a coverage limitation, not represented as a PASS claim.

## 4. Known limitations

- The supported lexer is a bounded initial profile, not complete Paradox localization grammar coverage.
- Non-UTF-8 Git paths are rejected; no base64 path representation is implemented.
- Inline trailing comments after a closing quote are rejected pending source-corpus evidence.
- The comparator provides lexical/key-coverage evidence only and does not validate translation meaning or game parser behavior.
- The implementation has not been run against a representative full EU5 source/target corpus.
- No production inventory was run; A1 remains separately gated by Project Owner snapshot inputs.
- Structural schema validation and synthetic tests do not prove factual extraction correctness against a production corpus.

## 5. Validation disposition

The follow-up correction at exact code/test commit `6576bfc89a1dec67f42bf0d97797bc43d3a895fa` has execution evidence from workflow run `53108800423`, with all recorded workflow steps and overall exit code 0. This closes the prior statement that the correction had not yet been executed.

Independent Review Round 3 was completed with disposition DOCUMENTATION CORRECTION VERIFIED — PASS WITH RECORDED CLI COVERAGE LIMITATION (PR comment 8276395864). The Project Owner approved the A2 implementation candidate with that limitation (EU5VH-DEC-WA-A2-001; PR comment 8276470728). Execution PASS and candidate approval are not final TEC-02 acceptance or Workstream A acceptance.

## 6. Historical correction record

The original implementation and static correction evidence remain preserved:
- A literal `\\n` sequence between Python statements was replaced with an actual source newline.
- Occurrence identity construction was corrected to use a Python NUL escape sequence.
- The token-preservation fixture was corrected to include a real comment and assert five physical lines.
- These corrections were followed by fresh syntax, A2, historical-suite and schema checks at the then-current code/test SHA.

Earlier evidence at `8b12d8467f4fea3c761fed85addcbdbbf6fc0a3a`, `8bb38d6504379c13c9c4f865b8636606fdefcd59`, and `0d9f7c7797134cb119f183b5cd3d5f089f15b0a8` remains historical and is not overwritten by the new workflow evidence.

## 7. Scope and authority boundaries

- No localization .yml, source baseline, manifest, A1 production inventory, or A3 deliverable was changed or generated.
- No TEC-02 PASS or final Workstream A acceptance is claimed.
- PR #22 remains Open and Draft.
- No merge or Draft-status change is authorized by this correction pass.


## 8. Project Owner decision — 2027-01-01

The Project Owner approved the A2 implementation candidate subject to the recorded standalone CLI coverage limitation.

- Decision Record: `EU5VH-DEC-WA-A2-001`.
- GitHub decision comment: [8276470728](https://github.com/NguyenTuong1605/EU5VH-revision/pull/22#issuecomment-8276470728).
- Independent Review Round 3: [8276395864](https://github.com/NguyenTuong1605/EU5VH-revision/pull/22#issuecomment-8276395864).
- Accepted limitation: `validate-report` was not independently invoked as a standalone workflow smoke test. Unit coverage of report-validation logic does not establish CLI invocation coverage.

This is candidate-level approval only. It does not declare TEC-02 PASS, authorize merge, authorize Draft-to-Ready transition, or complete Workstream A. The exact tested code/test SHA and historical evidence above remain unchanged.


## 9. Commission authorization clarification — 2027-01-01

The Project Owner decision recorded in EU5VH-DEC-WA-A2-001 accepts the implementation candidate only. It does not constitute approval or commissioning of EU5VH-COMMISSION-WA-A2-001 v0.1. The Commission remains **DRAFT — PENDING PROJECT OWNER APPROVAL** unless and until a separate explicit Commission approval is recorded. This distinction is preserved notwithstanding the candidate-level acceptance. No merge, Draft-to-Ready transition, TEC-02 final acceptance or Workstream A final acceptance is implied.
