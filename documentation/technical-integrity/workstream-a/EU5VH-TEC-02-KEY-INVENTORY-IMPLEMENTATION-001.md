# EU5VH-TEC-02 — Key Inventory Implementation Record

- **Document ID:** EU5VH-TEC-02-KEY-INVENTORY-IMPLEMENTATION-001
- **Version:** 0.1
- **Status:** DRAFT — IMPLEMENTATION CANDIDATE; FOLLOW-UP CORRECTION IMPLEMENTED; REVALIDATION PENDING
- **Commission:** EU5VH-COMMISSION-WA-A2-001 v0.1
- **Implementation branch:** commission/wa-a2-key-inventory
- **Implementation candidate code/test commit:** 0d9f7c7797134cb119f183b5cd3d5f089f15b0a8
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

## 3. Added regression coverage

The new test module currently defines tests for:
- key spelling, case, version markers, duplicate occurrences and protected token preservation;
- multiline values and line ranges;
- escaped quote handling;
- malformed key-like records;
- unterminated values;
- invalid UTF-8;
- reading the pinned Git blob rather than mutable working-tree content;
- source/target comparison and missing-key reporting;
- many-to-one path-map rejection.

**Execution state: EXECUTED.** The suite was run at commit `0d9f7c7797134cb119f183b5cd3d5f089f15b0a8` in a clean detached checkout.

### Validation evidence (2027-01-01)

- Environment: Python `3.14.2`; Linux `6.8.0-1073-azure x86_64`.
- Repository HEAD before/for validation: `0d9f7c7797134cb119f183b5cd3d5f089f15b0a8`.
- Historical validation at earlier implementation commit `8b12d8467f4fea3c761fed85addcbdbbf6fc0a3a` remains preserved; it was not used to replace the final correction validation.
- SHA reconciliation: prior code/test evidence is preserved. Commit `8bb38d6504379c13c9c4f865b8636606fdefcd59` added report-contract corrections. Commit `0d9f7c7797134cb119f183b5cd3d5f089f15b0a8` added strict inventory parse-contract enforcement and is the exact final code-validation SHA.
- Worktree before validation: clean.
- Worktree after validation: clean after generated `__pycache__` directories were removed.
- Python syntax compilation: PASS, exit code 0.
- A2 unittest suite: PASS, 14 tests, 0 failures, 0 errors, exit code 0.
- Historical correction suite: PASS, 53 tests, 0 failures, 0 errors, exit code 0.
- Corpus validation: PASS, 49 fixtures, 41 executable, 8 evidence-only, exit code 0.
- The corpus validator reports `TOOL_BEHAVIOR_TEST: NOT_RUN`; this is not an A2 test execution.
- JSON Schema validator: `jsonschema 4.26.0` with Draft 2020-12; representative inventory and drift-report artifacts were structurally valid with 0 errors.
- Representative artifact validation used temporary synthetic Git repositories and temporary `/tmp` outputs; no A1 production inventory was executed.

### Added edge coverage

- Key case preservation and duplicate occurrence identity.
- Cross-file duplicate preservation.
- Existing-output overwrite refusal.
- Semantic report-validator rejection of inconsistent counts, classification truth, and row shapes.
- Strict inventory parse-contract rejection for missing/null fields and PASS-with-errors/unresolved states.
- Explicit comment counting through a real comment fixture.
- The suite also covers version markers, escaped quotes, multiline values, malformed records, unterminated values, invalid UTF-8, pinned Git blobs, missing keys and many-to-one path mapping.

### Static correction pass (2027-01-01)

A read-only source inspection identified and corrected three defects before execution:

- A literal `\n` sequence had been embedded between two Python statements in the comparator, making the source syntactically invalid. It was replaced with an actual source newline.
- Occurrence identity construction used the two-character separator `\0` rather than a NUL delimiter. Both identity construction sites now use `\0` as a Python escape sequence, producing a NUL separator at runtime.
- The token-preservation fixture had no explicit comment line while asserting one comment and also had an outdated physical-line count. It now includes a real comment and asserts five physical lines.

These corrections were followed by fresh Python compilation, A2 unittest execution, historical correction-suite execution and JSON Schema validation.

## 4. Known limitations and pending validation

- The supported lexer is a bounded initial profile, not complete Paradox localization grammar coverage.
- Non-UTF-8 Git paths are rejected; no base64 path representation is implemented.
- Inline trailing comments after a closing quote are rejected pending source-corpus evidence.
- The current comparator is lexical/key-coverage evidence only and does not validate translation meaning or game parser behavior.
- The implementation has not yet been run against a representative full EU5 source/target corpus.
- No production inventory was run; A1 remains separately gated by Project Owner snapshot inputs.
- JSON Schema structural validation is complete for representative actual artifacts; full external independent review and production-corpus validation remain outside this run.

## 5. Completed validation and remaining disposition

1. Python syntax compilation and the isolated unittest suite were run in a clean environment.
2. The existing correction regression suite was run to detect integration regressions.
3. Representative inventory and report instances were validated against the versioned JSON Schemas.
4. Parser behavior was reviewed against representative synthetic and source-derived samples; no production A1 inventory was run.
5. Exact environment, commands, tested SHA and exit codes are recorded in this PR thread and this implementation record.
6. Project Owner acceptance and independent review remain required; passing execution evidence does not authorize final A2 acceptance.

## 6. Disposition

This is an implementation candidate submitted for technical review. A2-AC-07 and A2-AC-08 are supported by execution evidence at commit `0d9f7c7797134cb119f183b5cd3d5f089f15b0a8`. Project Owner final acceptance and Independent Review disposition remain outside this execution record. No TEC-02 PASS or final Workstream A acceptance is claimed.

## 7. Follow-up correction — complete inventory schema/CLI contract

Following independent review comment 8276163025, the CLI validator was expanded to enforce the complete key-inventory-v0.1.schema.json contract before accepting an inventory:

- All top-level required fields, types, non-empty constraints, and additionalProperties:false are enforced.
- Snapshot required fields, SHA formats, and closed-object shape are enforced.
- File-row required fields (path, mode, blob_sha, size_bytes, stats, parse-state fields, and records), types, and closed-object shape are enforced.
- Record required fields, types, integer bounds, version-marker nullability, digest format/content, and closed-object shape are enforced.
- Boolean values are explicitly rejected where JSON Schema requires integers.
- The existing strict PASS-only parse-state contract remains in force.

Added regression cases cover missing tool_version, requested_root, file mode, size_bytes, stats, and record version_marker; wrong types for representative fields; boolean-as-integer rejection; and unexpected properties at top-level and record-level.

**Correction commits:**
- Validator implementation commit: 28407b2566d36e1872da9f077a9e3962402bb86e.
- Regression test commit / exact code-and-test tree: 6576bfc89a1dec67f42bf0d97797bc43d3a895fa.

**Follow-up validation status: NOT RUN.** This assistant can update and inspect repository files but cannot execute the repository's Python/test commands in the connected GitHub environment. The earlier 14/14 A2 test result, 53/53 historical suite result, corpus/scanner checks, and representative JSON Schema validation remain historical evidence at code/test SHA 0d9f7c7797134cb119f183b5cd3d5f089f15b0a8; they do not validate these new commits. Copilot or another execution environment must rerun the required commands at 6576bfc89a1dec67f42bf0d97797bc43d3a895fa before the next independent review.

No localization .yml, source baseline, manifest, A1 production inventory, A3 deliverable, or historical evidence was changed. No merge, Draft-status change, or TEC-02 PASS is claimed.
