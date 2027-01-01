# EU5VH-TEC-02 — Key Inventory Implementation Record

- **Document ID:** EU5VH-TEC-02-KEY-INVENTORY-IMPLEMENTATION-001
- **Version:** 0.1
- **Status:** DRAFT — IMPLEMENTATION CANDIDATE; TESTS NOT RUN
- **Commission:** EU5VH-COMMISSION-WA-A2-001 v0.1
- **Implementation branch:** commission/wa-a2-key-inventory
- **Implementation candidate code/test commit (static correction baseline):** 9183400492811073c8b5c1d436e17f3481bfed1b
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

**Execution state: NOT RUN.** No Python interpreter/test execution environment was available through the connected repository actions in this work session. The presence of tests is not evidence that they pass. Syntax, runtime behavior, schema conformance and test outcomes remain unverified until run at an exact commit in a suitable environment.

### Static correction pass (2027-01-01)

A read-only source inspection identified and corrected three defects before execution:

- A literal `\\n` sequence had been embedded between two Python statements in the comparator, making the source syntactically invalid. It was replaced with an actual source newline.
- Occurrence identity construction used the two-character separator `\\0` rather than a NUL delimiter. Both identity construction sites now use `\\0` as a Python escape sequence, producing a NUL separator at runtime.
- The physical-line assertion in the token-preservation test expected five lines although its fixture contains four physical lines. The expected count is now four.

These are source-level corrections only. No Python compilation, test execution, correction-suite execution, inventory run or JSON Schema validation has been performed. Both schema files were successfully parsed as JSON text during static inspection; this does not establish JSON Schema validity or conformance of generated artifacts.

## 4. Known limitations and pending validation

- The supported lexer is a bounded initial profile, not complete Paradox localization grammar coverage.
- Non-UTF-8 Git paths are rejected; no base64 path representation is implemented.
- Inline trailing comments after a closing quote are rejected pending source-corpus evidence.
- The current comparator is lexical/key-coverage evidence only and does not validate translation meaning or game parser behavior.
- The implementation has not yet been run against a representative full EU5 source/target corpus.
- No production inventory was run; A1 remains separately gated by Project Owner snapshot inputs.
- The new test suite and JSON schemas have not been executed/validated by an external JSON Schema validator.

## 5. Required next validation

1. Run Python syntax compilation and the new isolated unittest suite in a clean environment.
2. Run the existing correction regression suite to detect integration regressions.
3. Validate sample inventory and report instances against the versioned JSON Schemas using an available validator.
4. Review parser behavior against representative source-derived samples without running production A1 inventory.
5. Record exact environment, commands, tested SHA, exit codes, stdout/stderr and artifact hashes.
6. Resolve every failure before requesting Project Owner acceptance of A2.

## 6. Disposition

This is an implementation candidate submitted for technical review, not a completed A2 deliverable. A2-AC-07 and A2-AC-08 remain OPEN until tests are actually executed and evidenced. No TEC-02 PASS or final Workstream A acceptance is claimed.
