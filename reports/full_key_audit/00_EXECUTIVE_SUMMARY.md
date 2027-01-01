# EU5VH Full Key Audit - Executive Summary (Corrected)

**Audit ID:** `EU5VH-AUDIT-CORRECTION-001`
**Objective:** Corrected full comparison of English `source/` (v1.4.10) with
legacy Vietnamese `Europa Universalis V Viet hoa/` (v1.2.4) under corrections
R-01 through R-04.
**Repository:** `NguyenTuong1605/EU5VH-revision`
**Base commit (working tree):** `f69fceed3a027a1ce13df3a7ca60b3e3963a27ba`
**Original audit baseline (immutable):** `audit/full-repository-audit-v1.4.10` at
`f69fceed3a027a1ce13df3a7ca60b3e3963a27ba`
**Correction branch:** `audit/full-repository-audit-correction-1`
**Generated (UTC):** `2027-01-01T02:36:25.664112+00:00`

## Overall Result

**CORRECTED AUDIT COMPLETED WITH LIMITATIONS** - The earlier audit figures were
invalid because the original parser required keys at column 0 while real entries
are indented. This report replaces those figures with results verified against
the pinned source tree. No localization files were modified.

## Inventory and Parsing

- Source files: **584**; Vietnamese files: **518**
- Files at matching relative path (both): **517**
- Source-only files: **67**; Vietnamese-only files: **1**
- Parsed source valid entries/occurrences: **253,404**
  across **253,404** composite identities
  (source parse issues: **0**)
- Parsed Vietnamese valid entries/occurrences: **220,968**
  across **220,968** composite identities
  (target parse issues: **2**)
- Source entry count matches grammar evidence expected `253,404`:
  **True**
- Source manifest verification (`EU5VH-SOURCE-MANIFEST-001`): **True**
  (584/584
  Git blob identities match after CRLF-to-LF normalization for Git blob hashing;
  see `08_PARSER_AND_METHOD_LIMITATIONS.md`).
- Malformed target declarations excluded from valid entries: **2**
  (these cause **2** missing-key rows with classification
  `SOURCE_ONLY_TARGET_MALFORMED_DECLARATION`; see `11_PARSE_ISSUES.csv`).

## Reconciliation (Composite Identity: file_path + key)

- Matched composite pairs: **218,459**
- Matched unchanged (exact raw value equality): **105,359**
- Matched source-changed (raw values differ): **113,100**
- Source-only occurrences (missing from Vietnamese at same composite path):
  **34,945**
- Vietnamese-only occurrences (extra at same composite path):
  **2,509**
- Source/target excess occurrences inside matched composites:
  **0** /
  **0**
- Same-key cross-file relationships (reported separately from renames):
  **174**

## Duplicate Analysis

- Source within-file duplicate groups / extra occurrences: **0** / **0**
- Vietnamese within-file duplicate groups / extra occurrences: **0** / **0**
- Source cross-file key reuse / Vietnamese cross-file key reuse:
  **0** / **0**
- Every occurrence is preserved with an occurrence index. The parser and
  reconciliation logic were regression-tested with synthetic duplicate fixtures.

## Technical Token Review

- Technical token finding rows: **4,853**
- Entries with at least one finding: **4,116**
- Missing/extra multiset findings: **4,805**
- Order-only informational findings: **48**
- By category: {"BRACKET_STRUCTURE": 5, "DOLLAR_PLACEHOLDER": 835, "ESCAPED_QUOTE": 3, "FORMAT_DIRECTIVE": 1, "FORMAT_TAG": 358, "FORMAT_TAG_CLOSE": 315, "ICON": 53, "NEWLINE": 250, "SCOPE_VARIABLE": 3033}
- By difference type: {"EXTRA_IN_TARGET": 408, "MISSING_AND_EXTRA_IN_TARGET": 2197, "MISSING_IN_TARGET": 2195, "ORDER_DIFFERENCE": 48, "STRUCTURE_DIFFERENCE": 5}

These are exact token differences requiring review. They are **not** all
translation defects: possible causes include source version changes,
localization-specific token order, target-language grammar, and genuine errors.
Order-only differences are flagged as informational review items, not defects.

## Rename / Replacement Candidates (R-04)

- Candidate rows (one best candidate per unmatched source occurrence):
  **353**
- Unique best rows: **351**; tied-best rows:
  **2**
- Confidence: {"HIGH": 26, "LOW": 248, "MEDIUM": 79}
- Score formula: `0.70*name_similarity + 0.20*value_similarity + 0.10*file_score`
  with threshold `0.65`; candidate generation domain:
  same-file trigram candidates plus cross-file exact-value/casefold-key matches.
- All rows are hypotheses with `manual_verification_required=YES`; no rename or
  deletion is approved.

## Major Findings

1. Corrected parsing recovers **253,404** source entries and
   **220,968** target entries (plus **2** malformed
   target declarations).
2. Composite reconciliation yields **34,945** source-only
   occurrences and **2,509** target-only occurrences;
   **113,100** matched keys have differing raw values
   across the v1.2.4 -> v1.4.10 gap.
3. **174** exact-key cross-file
   relationships are reported separately as possible file moves.
4. **4,853** technical token review findings are reported by
   token type and exact identity; they are review candidates, not confirmed defects.
5. **353** heuristic rename/replacement candidates require manual
   verification; confidence distribution is disclosed.

## Consistency Checks

- Internal consistency checks passed at generation time: **16/16**
  (details in `audit_manifest.json` -> `consistency_checks`).
- Source manifest Git blob verification: **584** matched,
  **0** mismatched.
- Deterministic input inventory digests (SHA-256):
  source `2924fa984f53e06ef05784c61d074f4f9a258f838e9ac802ba5e9818c8d8b594`,
  target `d8dad92ed055520c3a91ba2796e95bd2f23f206197fecf9b576df3706986f4f9`.

## Risks and Limitations

- Parser and token checks are lexical/structural only; no EU5 runtime parser
  validation was performed. See `08_PARSER_AND_METHOD_LIMITATIONS.md`.
- Version gap v1.2.4 vs v1.4.10 can explain many source-changed keys and token
  differences; hypotheses are not converted into facts.
- Unescaped internal quotes are observed in real files and handled by a
  line-ending-quote heuristic (`15` source,
  `305` target entries); runtime acceptance is
  unverified.
- Rename detection is heuristic and bounded to the documented candidate domain.

## Report Files

- `00_EXECUTIVE_SUMMARY.md`
- `01_FILE_CLASSIFICATION.csv`
- `02_MISSING_KEYS.csv`
- `03_EXTRA_KEYS.csv`
- `04_RENAMED_REPLACED_CANDIDATES.csv`
- `05_TECHNICAL_MISMATCHES.csv`
- `06_MANUAL_REVIEW_QUEUE.csv`
- `07_SYNC_RECOMMENDATIONS.md`
- `08_PARSER_AND_METHOD_LIMITATIONS.md`
- `09_CROSS_FILE_KEY_RELATIONSHIPS.csv`
- `10_DUPLICATE_ANALYSIS.csv`
- `11_PARSE_ISSUES.csv`
- `audit_manifest.json`
