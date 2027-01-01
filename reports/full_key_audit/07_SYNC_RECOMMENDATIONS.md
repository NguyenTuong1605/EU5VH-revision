# EU5VH Synchronization Recommendations (Corrected Audit)

**Generated (UTC):** 2027-01-01T02:36:25.664112+00:00
**Source baseline:** `source/` English v1.4.10
**Target:** `Europa Universalis V Viet hoa/` legacy Vietnamese v1.2.4
**Correction scope:** R-01 parser, R-02 composite identity, R-03 full re-audit,
R-04 rename/replacement candidates
**Base commit:** `f69fceed3a027a1ce13df3a7ca60b3e3963a27ba`

## Corrected Summary

- Source files: 584 | Vietnamese files: 518
- Source valid entries: 253,404
- Vietnamese valid entries: 220,968
- Matched composite pairs: 218,459
- Matched unchanged: 105,359
- Matched source changed: 113,100
- Missing from Vietnamese (source-only occurrences): 34,945
- Extra in Vietnamese (target-only occurrences): 2,509
- Technical token review findings: 4,853
- Rename/replacement candidates: 353
- Same-key cross-file move candidates: 174
- Malformed target declarations: 2
- Duplicates: source within-file 0,
  target within-file 0,
  source cross-file reuse 0,
  target cross-file reuse 0

## Recommendations by Category

### 1. Matched Unchanged
Exact raw values are equal for 105,359 occurrence pairs.
This is a reconciliation fact only; it does not approve release or semantic
quality.

### 2. Matched Source Changed
113,100 matched composite keys have differing raw
source/target values. Review against v1.4.10 change semantics; do not overwrite
translations automatically.

### 3. Technical Token Review
4,853 token review findings across 4,116 entries.
4,805 are missing/extra multiset differences;
48 are order-only informational differences. These are
not all translation defects; inspect `05_TECHNICAL_MISMATCHES.csv` and
`06_MANUAL_REVIEW_QUEUE.csv`.

### 4. Source-Only (Needs Translation or File-Move Verification)
34,945 source-only occurrences. Two target-side
malformed declarations are flagged separately; 174 keys
also appear in different target files and may be file-move candidates rather
than missing translations.

### 5. Target-Only (Possible Obsolete / Relocated Entries)
2,509 target-only occurrences; investigate
provenance and cross-file relationships before removal.

### 6. Rename / Replacement Candidates
353 heuristic candidates; all require manual verification
and none are approved renames. Tied-best rows: 2.

### 7. Entries That Must Not Be Automatically Modified
- Any key with technical findings, malformed declarations, rename candidates,
  non-matching path relationships, duplicates, or ambiguous evidence.
- Do not auto-synchronize, auto-rename, auto-delete, or overwrite duplicate
  occurrences.
