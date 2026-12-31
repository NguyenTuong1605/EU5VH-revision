# EU5VH — TECHNICAL INTEGRITY TEST CORPUS

- Corpus ID: `EU5VH-TECH-CORPUS-001`
- Version: `0.1`
- Status: **DRAFT — BASELINE FOR VALIDATOR DEVELOPMENT**
- Specification: `EU5VH-TECH-001 v0.1`
- Fixture data: `test_cases.json`

## 1. Purpose

This corpus defines deterministic synthetic test pairs for the seven mismatch classes in the Technical Integrity Review Specification. It is intended to test token extraction, structural comparison, triage behavior and reporting.

It is not a complete formal grammar for EU5 localization files. All fixtures are synthetic and must be checked against the exact target game's parser before being treated as parser-conformance tests.

## 2. Expected result vocabulary

- `PASS`: the checker recognizes the pair as structurally acceptable under the stated test rule.
- `DETECT`: the checker identifies a difference that requires classification.
- `REVIEW_REQUIRED`: syntax or semantic intent cannot safely be decided automatically.
- `FAIL`: the fixture contains a confirmed invariant violation under the test rule.

A `DETECT` result is not synonymous with a confirmed translation defect.

## 3. Test matrix

| ID | Category | Scenario | Expected |
|---|---|---|---|
| SCOPE-001 | Scope/variable | Exact token preserved | PASS |
| SCOPE-002 | Scope/variable | Token moved for Vietnamese word order | REVIEW_REQUIRED |
| SCOPE-003 | Scope/variable | Token identifier mutated | FAIL |
| QUOTE-001 | Quote structure | Valid outer string delimiters | PASS |
| QUOTE-002 | Quote structure | Valid escaped quote inside string | PASS |
| QUOTE-003 | Quote structure | Missing closing delimiter | FAIL |
| DOLLAR-001 | Dollar placeholder | Identifier and modifier preserved | PASS |
| DOLLAR-002 | Dollar placeholder | Placeholder moved in sentence | REVIEW_REQUIRED |
| DOLLAR-003 | Dollar placeholder | Placeholder identifier changed | FAIL |
| FORMAT-001 | Format tag | Balanced tag preserved | PASS |
| FORMAT-002 | Format tag | Visible text translated inside balanced tag | PASS |
| FORMAT-003 | Format tag | Closing marker missing | FAIL |
| NEWLINE-001 | Newline | Newline sequence preserved | PASS |
| NEWLINE-002 | Newline | Newline removed | DETECT |
| NEWLINE-003 | Newline | Newline position changed while count remains equal | REVIEW_REQUIRED |
| ICON-001 | Icon | Icon token preserved | PASS |
| ICON-002 | Icon | Surrounding visible text translated | PASS |
| ICON-003 | Icon | Icon identifier changed | FAIL |
| ESCQUOTE-001 | Escaped quote | Escape sequence preserved | PASS |
| ESCQUOTE-002 | Escaped quote | Text around escaped quote translated | PASS |
| ESCQUOTE-003 | Escaped quote | Escape marker removed | FAIL |

## 4. Interpretation rules

1. Token identity must be checked exactly; matching counts alone are insufficient.
2. A token's position may change in translation. Position changes should be reported separately from token mutations.
3. A moved scope or placeholder requires semantic review because syntactic preservation alone cannot prove correct runtime association.
4. Newline changes are detected, not automatically rejected. Some UI contexts may permit layout changes, but they require explicit evidence.
5. Formatting examples use illustrative tag syntax. Confirm the precise tag grammar and nesting rules against EU5 before implementing parser-level assertions.
6. The quote fixtures test string-boundary and escape invariants, not every YAML or Paradox-specific quoting rule.
7. The corpus should grow whenever a real-world edge case is discovered. Do not silently change an existing fixture's expected result; version the change and document its rationale.

## 5. Exit criteria for validator development

- All 21 fixture IDs are executed and reported.
- Every fixture produces its documented expected result.
- No fixture is silently skipped.
- Unsupported syntax returns `REVIEW_REQUIRED`, not PASS.
- The report includes fixture ID, category, expected result, actual result and pass/fail status.
- A run records validator version, corpus version and target game version.

## 6. Deferred work

- Validate every fixture against the actual EU5 localization parser.
- Add parser-derived examples for nested scopes, complex function arguments, placeholder modifiers and nested formatting.
- Add encoding, BOM, duplicate-key and multiline-string cases.
- Add regression fixtures from reviewed real-world findings, with private or sensitive content excluded.
- Establish a CI execution command after the validator implementation and repository workflow are approved.
