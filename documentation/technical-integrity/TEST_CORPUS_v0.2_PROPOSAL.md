# EU5VH — TECHNICAL INTEGRITY TEST CORPUS

- Corpus ID: `EU5VH-TECH-CORPUS-001`
- Version: `0.2`
- Status: **DRAFT — PROPOSED**
- Specification: `EU5VH-TECH-001 v0.1`
- Fixture data: `test_cases_v0.2.json`
- Grammar evidence: `EU5_LOCALIZATION_GRAMMAR_EVIDENCE.md`

## 1. Scope

This proposal extends v0.1 without modifying the approved v0.1 baseline:

- All v0.1 fixture IDs and expected outcomes are preserved in `test_cases_v0.2.json`.
- All 21 v0.1 fixture objects are retained exactly as defined in the approved v0.1 corpus; evidence metadata for v0.2 does not get injected into those objects.
- New fixtures add source-grounded examples and parser ambiguity cases.
- No localization file or validator implementation of the game grammar is included.

## 2. v0.2 additions

The proposal adds coverage for:

- Actual key structure and lack of observed numeric key marker
- UTF-8 BOM and line-ending samples
- Duplicate-key detection
- Escaped quote and apostrophe boundaries
- Literal `\n` and physical newline ambiguity
- Simple, nested and function-call bracket expressions
- Quoted and parenthesized function arguments
- Plain, modified and adjacent dollar placeholders
- Simple, parameterized and nested formatting tags
- Distinct control directives such as `#indent_newline:2`
- Icon tokens
- Unsupported or runtime-dependent syntax using `REVIEW_REQUIRED`

## 3. Source-derived evidence policy

Every new fixture records:

- Stable fixture ID
- Category
- Scenario
- Source evidence reference
- Evidence status
- Input pair or sample
- Expected result
- Explicit assertion

New source-derived fixtures refer to exact file and line evidence in the v1.4.10 source tree. Synthetic ambiguity fixtures are labeled explicitly and do not claim source parser conformance.

## 4. Expected outcome policy

- `PASS`: source-derived structural evidence supports the invariant and no unsupported assumption is made.
- `DETECT`: a layout or structural difference exists but does not establish a defect.
- `REVIEW_REQUIRED`: source evidence is insufficient to determine parser-valid or runtime semantics.
- `FAIL`: a clear invariant violation is represented, such as exact token mutation or missing closing syntax.

Moving a dynamic token remains `REVIEW_REQUIRED` unless a fixture has an explicitly separate invariant.

## 5. Coverage and exit criteria

The v0.2 JSON must:

- Parse successfully
- Contain no duplicate fixture IDs
- Preserve all v0.1 fixture IDs and expectations
- Include at least one positive, negative and ambiguous fixture where source evidence supports the category
- List coverage by category and expected outcome
- Refer every new source-derived case to an exact source file and key or line
- Keep unresolved parser behavior visible as `REVIEW_REQUIRED`
- Distinguish `EXECUTABLE` fixtures from `EVIDENCE_ONLY` records
- Protected tokens are asserted against parsed source/target samples; retained v0.1 fixtures use category-specific token extraction because their original schema has no `protected_tokens` field

## 5.1 Proposed v0.2 coverage

The generated v0.2 JSON contains 49 fixtures:

- 21 preserved v0.1 fixtures
- 28 new fixtures
- 41 executable fixtures
- 8 evidence-only fixtures

Executable fixtures include the 21 retained v0.1 synthetic fixtures plus 20 executable v0.2 fixtures. Evidence-only records do not inflate executable coverage.

The exact v0.1 baseline is snapshotted at `tests/fixtures/test_cases_v0.1_baseline.json`. Its provenance is the `docs/technical-integrity-foundation-v0.1` branch at commit `854677557989bbe42865efc091fbc685dd2b0b61`; the snapshot SHA-256 is recorded in the v0.2 JSON and checked by the repository validator.

Run the complete JSON, schema, protected-token and baseline-preservation validation from the repository root:

```sh
python3 tests/validate_corpus_v0_2.py
python3 tests/test_correction_pass.py --json-out tests/correction_pass_negative_results.json
python3 tests/scan_grammar_evidence_v0_1.py > /tmp/eu5vh_source_scan.json
python3 -m compileall -q tests
git diff --check
```

The correction runner's JSON report contains separate `CORPUS_VALIDATION` and
`TOOL_BEHAVIOR_TEST` result objects, a per-test result list, test polarity
totals, fixture test-level coverage, and evidence-status counts. A behavior-test
pass rate counts executed test methods only; it never treats evidence-only
fixtures or corpus-schema checks as behavior-test passes.

The standard-library-only validator returns a non-zero exit code on failure and prints the per-ID v0.1 baseline comparison.

Validation includes 21 per-ID comparisons of the complete JSON fixture objects, not just the required field subset. The validator also reports token assertions for each executable fixture; the retained v0.1 cases use category-specific extraction because their original objects have no v0.2 metadata.

For v0.2 `EXECUTABLE` fixtures, `protected_tokens` must be present and non-empty unless
the fixture category is explicitly declared as a category-specific exception.
`DUPLICATE_KEY` is the controlled exception: corpus validation checks that
`input_sample` contains repeated declarations, while separate tool behavior tests
exercise the actual duplicate registry. Collisions retain all declarations; no
first-value/last-value loading precedence is inferred.

The scanner CLI requires `--source-root` to resolve exactly to the `source_root`
declared in `EU5_V1.4.10_SOURCE_MANIFEST.json`. A mismatched source root is rejected
before any success report is emitted.

Corpus/schema validation and tool behavior tests are separate report categories:
the corpus validator emits `CORPUS_VALIDATION: PASS` and explicitly reports
`TOOL_BEHAVIOR_TEST: NOT_RUN`. The correction test runner reports both categories
independently. Schema acceptance is not a tool-behavior pass, and the test tools
do not claim to execute the EU5 parser.

For v0.2 `QUOTE_STRUCTURE` fixtures, validation distinguishes unescaped quotes from
quotes escaped by an odd number of preceding backslashes. It rejects missing closers,
extra quotes, multiple quoted values, and extra text after a closed value. This lexical
check is fixture-corpus validation only and does not claim EU5 parser conformance.
The opening unescaped delimiter must be the first non-whitespace character in the
field; the closing delimiter must be its last non-whitespace character.

Every fixture has a separate `fixture_metadata` entry keyed by fixture ID.
`test_purpose` is either `CORPUS_VALIDATION` or `TOOL_BEHAVIOR_TEST`;
`test_level` is either `TOKEN_LEVEL` or `STRING_LEVEL`. The metadata map includes
the inherited v0.1 IDs without modifying their baseline objects. Coverage is
reported by level and fixture classification; evidence-only fixtures are not
included in executable counts or pass rates. `test_result` in validation
reports is independent of each fixture's `evidence_status`. The validator marks
all fixture-level behavior results `NOT_RUN`; it reports corpus consistency
separately and does not turn schema checks into fixture passes.

Source references are bound by `source_provenance` to the manifest ID, source
commit, and tree. `source_reference_records` structurally validate manifest-listed
paths, file content, and line ranges, and retrieve the cited lines. Existing
references without explicit manual review are reported as
`EXISTING_REFERENCE_WITH_INSUFFICIENT_SEMANTIC_SUPPORT`; path/range existence
does not automatically establish semantic support.

Only formatting fixtures marked `GENERIC_CLOSE_LIFO` use ordered generic
`#...#!` stack validation. The generic close marker has no tag identity, and
this fixture-level rule is not generalized to control directives or asserted
as a complete parser grammar.

| Category | Fixture count |
|---|---:|
| `DOLLAR_PLACEHOLDER` | 6 |
| `DUPLICATE_KEY` | 2 |
| `ENCODING` | 2 |
| `ESCAPED_QUOTE` | 3 |
| `FORMAT_TAG` | 7 |
| `FORMAT_DIRECTIVE` | 1 |
| `ICON` | 6 |
| `KEY_STRUCTURE` | 3 |
| `NEWLINE` | 5 |
| `QUOTE_STRUCTURE` | 6 |
| `SCOPE_OR_VARIABLE` | 8 |

| Expected outcome | Fixture count |
|---|---:|
| `PASS` | 29 |
| `FAIL` | 11 |
| `DETECT` | 2 |
| `REVIEW_REQUIRED` | 7 |

## 6. Deferred runtime validation

The following require actual EU5 parser or game runtime verification:

- Acceptance of `:0` as a key/version declaration
- Alternative version markers
- Duplicate-key runtime behavior
- Complete bracket-function grammar
- Complete allowed dollar-placeholder modifier grammar
- Complete formatting-tag registry
- Escape behavior for backslashes beyond `\"` and `\n`
- Rendering of actual physical multiline values
- CRLF/BOM behavior in the game loader
