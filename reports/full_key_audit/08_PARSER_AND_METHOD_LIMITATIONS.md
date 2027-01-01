# Parser, Identity, and Method Limitations (Audit Correction)

**Audit ID:** `EU5VH-AUDIT-CORRECTION-001`
**Generated (UTC):** 2027-01-01T02:36:25.664112+00:00

## 1. Parsed Inputs

- Source: `source/**/*.yml` - 584 files,
  253,404 valid entries; parse issues 0.
- Target: `Europa Universalis V Viet hoa/**/*.yml` - 518 files,
  220,968 valid entries; parse issues 2.
- In this audit working tree, all observed files were UTF-8 with BOM and CRLF
  (584/584 source and
  518/518 target files with BOM;
  source line endings {"CRLF": 584},
  target line endings {"CRLF": 518}).
  The parser strips a leading UTF-8 BOM, supports UTF-8 decoding, and reads
  physical lines.

## 2. Corrected Parser Rules (R-01)

Supported:
- Optional leading whitespace before a key; key characters
  `[A-Za-z0-9_.-']`, exact case and punctuation preserved.
- Single-line quoted values with `\"` escaped quotes and other backslash
  sequences preserved verbatim (no unescaping/normalization).
- Observed unescaped internal double quotes: the parser chooses the first
  unescaped quote whose suffix is empty or begins with `#` (inline comment).
  This preserves real source values such as `""What is the Third Estate? Everything.""`.
- Trailing inline comments after the closing quote are excluded from the value.
- Blank lines, `#` comment lines (even if they contain key-like text), and
  `l_<language>:` headers are classified separately and never parsed as entries.
- Malformed declarations are reported in `11_PARSE_ISSUES.csv` and excluded
  from valid-entry reconciliation.

Unsupported / unverified constructs (documented, not silently assumed valid):
- Versioned key syntax `key:<digits> "value"` - not observed in this snapshot;
  detected as `unsupported_versioned_key_syntax` and excluded if encountered.
- Physical multiline quoted values / continuation lines - not observed; parser
  operates on physical lines and reports non-entry lines.
- Unquoted values (`key: value`) - 2 observed target lines
  (`events/DHE/flavor_fra_l_english.yml` lines 106 and 113) are reported as
  `malformed_unquoted_value`, excluded from valid entries, and their source keys
  appear as `SOURCE_ONLY_TARGET_MALFORMED_DECLARATION` (sensitivity: treating
  them as raw entries would move 2 rows from missing to matched changed).
- Escape semantics beyond preserving raw text are not interpreted; runtime
  expansion of `\n`, `\"`, or other sequences was not tested in game.
- Non-UTF-8 encodings, keys outside the documented character set, multiline
  YAML constructs, and unknown top-level directives are not supported and are
  reported as parse issues if observed.
- Formatting tag parameter grammars beyond identifiers and the observed
  `#indent_newline:<digits>` directive are not parsed; values remain opaque
  text. Runtime parser/UI conformance is unverified.

### Observed edge cases and sensitivity

- 15 source entries and
  305 target entries contain observed unescaped
  internal double quotes under the corrected closing-quote rule. For example,
  `government_l_english.yml` keys
  `SUBTAB_GOVERNMENT_PARLIAMENT_TT_FLAVOR_TEXT` and
  `SUBTAB_GOVERNMENT_VALUES_TT_FLAVOR_TEXT` retain their complete raw values on
  both sides. A strict parser stopping at the first unescaped quote would
  truncate these values to empty strings and could falsely report them as
  unchanged; the corrected parser reports their differing raw values.
- 2 observed malformed target declarations (unquoted values) are
  excluded from valid entries. Sensitivity: counting them as raw entries would
  move 2 rows from missing to matched changed
  (`source_only` 34,945 -> 34,943;
  `matched_source_changed` 113,100 -> 113,102),
  which is not applied in these reports.
- Trailing inline comments were excluded from values for
  10,705 source entries and
  7,243 target entries.

## 3. Composite Identity and Duplicates (R-02)

- Identity is `(relative POSIX file_path, exact localization_key)`, plus
  `occurrence_index` for repeated occurrences in the same file.
- Every occurrence is retained in ordered lists; matching pairs occurrences by
  index and reports excess/missing occurrences separately.
- Within-file duplicates and cross-file same-key reuse are reported separately
  in `10_DUPLICATE_ANALYSIS.csv`; same-key cross-file source/target
  relationships are in `09_CROSS_FILE_KEY_RELATIONSHIPS.csv`.
- No global key uniqueness assumption is made. Actual source and target files
  contain no within-file duplicate keys and no within-tree cross-file duplicate
  keys under this parser; regression tests verify preservation on synthetic
  duplicates.

## 4. Reconciliation and Technical Token Review (R-03)

- Values are compared as exact raw strings inside quotes (no trimming, case
  folding, or translation normalization). `matched unchanged` therefore means
  byte-equivalent raw values, not semantic approval.
- Token types compared by exact identity: `SCOPE_VARIABLE` (outermost balanced
  `[...]` expressions), `DOLLAR_PLACEHOLDER` (`$...$`), `FORMAT_TAG` (`#Name`),
  `FORMAT_TAG_CLOSE` (`#!`), `FORMAT_DIRECTIVE` (`#indent_newline:<digits>`),
  `ICON` (`@...!`), `ESCAPED_QUOTE` (`\"`), `NEWLINE` (`\n`), plus unmatched
  bracket structure counts.
- Multiset differences are classified as missing/extra token review findings;
  same-multiset order differences are informational `ORDER_DIFFERENCE` rows.
  Neither category confirms a translation defect: source version drift,
  language word order, or intentional adaptation can produce differences.
- Token extraction is lexical; nested/unknown formatting semantics, parameter
  text inside tags, and game runtime behavior are not validated. Overlapping
  token types can be extracted independently from the same raw substring.
- Malformed target declarations are excluded from matched entries; their
  source keys are reported as missing with an explicit malformed-declaration
  link rather than treated as translated.

## 5. Rename / Replacement Candidates (R-04)

- Candidate universe: unmatched source-only occurrences vs unmatched
  target-only occurrences with different key names (same-key moves are in 09).
- Candidate generation: same-file key-trigram pairs (Jaccard >= 0.5), plus
  cross-file pairs with exact raw value equality or lowercase key equality.
- Score = `0.70*name_similarity + 0.20*value_similarity + 0.10*file_score`
  (same file=1.0, same directory=0.5, otherwise 0.0), threshold 0.65; one best
  candidate per source occurrence, ties disclosed. Similarity uses lowercase
  character-trigram Jaccard.
- Confidence is heuristic (`HIGH >= 0.85`, `MEDIUM >= 0.75`, `LOW >= 0.65`);
  every row requires manual verification and no candidate is a confirmed rename
  or replacement. Candidates outside the documented generation domain may be
  missed; same-name moved keys are intentionally reported separately.

## 6. Source Manifest and Reproducibility Evidence

- Verified `documentation/technical-integrity/EU5_V1.4.10_SOURCE_MANIFEST.json` (`EU5VH-SOURCE-MANIFEST-001`):
  file count match **True**, path set match
  **True**, Git blob SHA-1 matches
  **584** with
  **0** mismatches, LF-normalized byte total
  **22,075,727** (expected
  **22,075,727**).
- Git blob identities use LF-normalized content (`.gitattributes` `* text=auto`);
  working-tree files in this audit checkout used CRLF, so CRLF is normalized to
  LF for the Git blob comparison (the check is portable to LF checkouts). The
  parser reads working-tree physical lines with BOM stripped; report inputs are
  pinned by the SHA-256 inventory digests in `audit_manifest.json`
  (`inputs.source_inventory_digest_sha256`,
  `inputs.target_inventory_digest_sha256`).
- `generated_at` timestamps vary per run; counts and inventory digests are
  deterministic for unchanged inputs. Internal consistency checks passed:
  **16/16** (see `audit_manifest.json` ->
  `consistency_checks`).

## 7. Audit Boundaries

This audit only reads `source/` and `Europa Universalis V Viet hoa/` and writes
new reports/audit scripts/tests on the correction branch. It does not modify
localization files, baseline corpora, DATA-001/002, architecture/glossary
baselines, or the immutable original audit commit.
