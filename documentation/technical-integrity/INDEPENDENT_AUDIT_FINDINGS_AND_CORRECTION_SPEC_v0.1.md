# Independent Audit Findings and Correction Specification v0.1

- Repository: `NguyenTuong1605/EU5VH-revision`
- Corpus: `EU5VH-TECH-CORPUS-001 v0.2`
- PR: `#3` (must remain open and unmerged)
- Issue: `#1` (must remain open)
- Status: correction requirements approved; corpus remains **DRAFT — PROPOSED**

## 1. Authority and boundaries

The repository owner approved this focused correction pass, consolidating
Independent Audit A (fixture/validator review) and Independent Audit B (scanner
reproducibility review). This document records the findings and acceptance
criteria; it does not approve the corpus or assert EU5 parser/game-runtime
conformance.

The v0.1 baseline objects and
[`test_cases_v0.1_baseline.json`](../../tests/fixtures/test_cases_v0.1_baseline.json)
are immutable. No source localization YAML, source manifest, scanner aggregate
logic, or pre-existing untracked report is in scope for modification.

## 2. Independent Audit A — findings

The review identified these test-integrity gaps in the v0.2 corpus and
validator:

1. Corpus/schema acceptance and behavior tests could be read as one result.
   Evidence-only records and validator self-checks needed explicit exclusion
   from tool-behavior pass rates.
2. Formatting checks compared protected-token counts but did not validate
   ordered nesting, unmatched closes, or missing closes. Generic `#!` closers
   do not encode tag identity, so only the observed generic LIFO structure may
   be asserted; other tag semantics remain unverified.
3. The duplicate-key corpus sample checked repeated text in the sample, not the
   duplicate detector. The report must retain every declaration and must not
   infer first-value/last-value loading precedence.
4. Token-only and complete-string coverage were combined. Fixture levels must
   distinguish `TOKEN_LEVEL` from `STRING_LEVEL`.
5. Evidence confidence and test outcomes were not independent dimensions.
   BOM/encoding observations and evidence-only fixtures must not be reported as
   parser acceptance.
6. Source references were free-form text. The validator needed to check pinned
   manifest/source identity, file membership and content, and line ranges while
   leaving semantic support to explicit human review.

## 3. Approved corrections and acceptance criteria

| Requirement | Accepted correction | Acceptance evidence |
|---|---|---|
| A-01 — result categories | Report `CORPUS_VALIDATION` and `TOOL_BEHAVIOR_TEST` separately. Each fixture has a declared purpose. Validator output must say tool behavior was not run. | Validator JSON and `tests/correction_pass_negative_results.json` expose separate `test_result` values; targeted separation test passes. |
| A-02 — formatting order | Apply generic LIFO validation only to explicitly declared `FORMAT_TAG` fixtures; preserve valid nesting and classify order/close errors. Keep directives separate. | Positive nested case and negative wrong-order, missing-close, excess-close, and equal-token-count cases assert exact issue codes. |
| A-03 — duplicate detection | Retain sample-level validation wording separately from detector tests. Exercise the scanner registry for same-file, cross-file, differing values, spacing/version markers, and comments. | Tests assert collision entries and original declarations remain; no precedence field or winner is produced. |
| A-04 — test levels | Store `TOKEN_LEVEL` or `STRING_LEVEL` metadata keyed by every fixture ID, outside inherited v0.1 objects. Report level and fixture-classification coverage separately. | Validator verifies complete metadata coverage; report lists level counts without combining them. Complete strings and isolated protected tokens are both represented. |
| A-05 — evidence vs result | Keep `test_result` separate from `evidence_status`; classify evidence-only fixtures as non-executable and exclude them from executable counts. | Reports provide result categories and evidence-status counts separately; tests assert all eight evidence-only records are excluded. |
| A-06 — source references | Bind corpus provenance to the source manifest and pinned commit/tree. Structurally validate manifest-listed paths, content hashes, and line ranges; retrieve referenced lines. | Tests exercise missing reference, invalid path, invalid range, content mismatch, unsupported kind, and insufficient semantic support. Structural retrieval is not described as semantic verification. |

The v0.1 fixture objects remain exactly as inherited. Their purpose/level
metadata lives in the separate v0.2 `fixture_metadata` map, so compatibility
metadata does not mutate those baseline objects.

## 4. Independent Audit B — reproduced measurements

The committed scanner is
[`scan_grammar_evidence_v0_1.py`](../../tests/scan_grammar_evidence_v0_1.py).
It verified source commit
`f00d85d3c54c3f138d0034020319c7b53dc58815`, tree
`e773aec22190b5e53a95ce136fb4d01e1f630e1b`, and all 584 manifest path/size/blob
identities.

`RAW_TEXT` includes comments and all other file contents. `ACTIVE_VALUE` counts
only extracted values from active key declarations. The reproduced occurrence
totals below are labeled by their actual scope; file presence is reported
separately:

| Construct | `RAW_TEXT` occurrences / files | `ACTIVE_VALUE` occurrences / files |
|---|---:|---:|
| Dollar-placeholder-shaped tokens | 48,128 / 382 | 48,025 / 381 |
| Matched bracket pairs | 124,184 / 475 | 123,742 / 473 |

The comment-only dollar file is
`source/customizable_localization_l_english.yml`. The comment-only bracket
files are `source/character_names_dynamic_l_english.yml` and
`source/localization_commands_l_english.yml`. Raw-text and active-value file
counts must not be interchanged.

Earlier report values remain present but are labeled
`HISTORICAL — UNVERIFIED`; they are not overwritten with reproduced values:

| Metric | Historical — unverified | Reproduced scanner |
|---|---:|---:|
| Dollar placeholders | 48,027 | 48,025 |
| Formatting closing markers | 8,389 | 8,388 |
| Literal `\n` escapes | 11,454 | 11,452 |
| Bracket expressions | 123,958 | 123,742 |

The prior bracket-expression definition/provenance is not recoverable and is
not conflated with the scanner's matched-pair and fully-balanced-expression
metrics.

The scan found two unmatched closing `]` characters on line 324 of
`source/general_tooltips_l_english.yml`, key
`COUNTRY_TOOLTIP_RULER_AND_HEIR`. This is recorded as a lexical imbalance only;
the source YAML remains untouched and no runtime-parser rejection is inferred.

The complete Audit B output is preserved at
[`evidence/eu5_localization_source_scan_f00d85d.json`](./evidence/eu5_localization_source_scan_f00d85d.json).
Its SHA-256 is
`49edda64870a83b2616decb853b2eadd9eb21d66cbc421913f012d073ff09e82`
(346,300 bytes). Scanner commit:
`fab5e6410c3115bdf7cc13a9317cdf96ad65f85e`; scanner blob:
`e210a6e3e4017759342e151feacbb4cafa5542be`.

Regenerate from the repository root with:

```sh
python3 tests/scan_grammar_evidence_v0_1.py > documentation/technical-integrity/evidence/eu5_localization_source_scan_f00d85d.json
```

## 5. Unresolved limitations

- All 28 new source-reference records are structurally resolved or identified
  as scan-only, but are marked `NOT_REVIEWED`; the validator reports these as
  `EXISTING_REFERENCE_WITH_INSUFFICIENT_SEMANTIC_SUPPORT`. A matching file and
  line do not prove a claim's meaning.
- Formatting validation covers the explicitly marked generic `#...#!` LIFO
  examples. It does not infer tag-specific matching semantics or the complete
  runtime grammar.
- Duplicate-key detection reports collisions only. No game loading precedence
  is established.
- Historical aggregate figures remain without recoverable source-line
  attribution; the historical bracket definition is also unverified.
- Scanner and corpus-validator outcomes establish lexical/schema/test-tool
  behavior only, not Paradox parser acceptance or in-game rendering.

## 6. Governance and immutability acceptance

Before the correction commit is published, verify:

- All 21 inherited v0.1 objects are unchanged and baseline SHA-256 remains
  `3611385672faffadb50df25a96b5bc4f762baba53fb377477b058340a5c70153`.
- No localization `.yml`, source manifest, scanner implementation, or
  pre-existing untracked report was modified.
- Corpus v0.2 remains **DRAFT — PROPOSED**.
- PR #3 remains **OPEN** and **UNMERGED**; Issue #1 remains **OPEN**.
- No approval, merge, or runtime-conformance claim is made.
