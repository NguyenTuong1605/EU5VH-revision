# EU5VH Full Key Audit — Executive Summary

**Audit Objective:** Comprehensive comparison of English source (v1.4.10) and Vietnamese legacy localization (v1.2.4)

**Repository:** NguyenTuong1605/EU5VH-revision
**Baseline Commit:** 576b48bda660036453a518524054caaa74c581a8
**Audit Date:** 2027-01-01T00:20:50.016708
**Audit Branch:** audit/full-repository-audit-v1.4.10

## Overall Result

**PASS WITH LIMITATIONS** - Audit substantially complete with identified limitations.

## File Statistics

- Source files: **584**
- Vietnamese files: **518**
- Files in both: **517**
- Source-only files: **67**
- Vietnamese-only files: **1**

## Key Statistics

- Total source keys: **31,183**
- Total Vietnamese keys: **30,455**
- Matched keys: **30,414**
  - Unchanged: 24,186
  - Source changed: 6,228
- Missing from Vietnamese (source-only): **769**
- Extra in Vietnamese (vi-only): **41**

## Technical Integrity

- Total mismatches: **77**
- SCOPE_VARIABLE: 45
- DOLLAR_PLACEHOLDER: 15
- NEWLINE: 14
- FORMAT_TAG: 2
- ESCAPED_QUOTE: 1

## Potential Renames/Replacements

- Candidates found: **0**
- HIGH confidence: 0
- MEDIUM confidence: 0
- LOW confidence: 0

## Major Findings

1. **Significant translation debt**: 769 source keys have no Vietnamese counterpart.
2. **Version divergence**: Vietnamese is v1.2.4 vs source v1.4.10; 6,228 matched keys have different source values.
3. **Technical integrity issues**: 77 mismatches detected, primarily in scope variables, format tags, and icons.
4. **Potential renames**: 0 candidates need verification.
5. **Legacy extra keys**: 41 Vietnamese keys not in current source.

## Risks and Limitations

- Parser is regex-based; may miss edge cases in Paradox syntax
- Rename detection uses simple similarity; complex renames may be missed
- Technical checks are syntactic only; no game parser validation
- Version gap (v1.2.4 vs v1.4.10) affects all comparisons
- Vietnamese localization may contain translations from different game versions

## Recommended Next Actions

1. **Priority 1**: Address technical integrity mismatches (CRITICAL/HIGH severity)
2. **Priority 2**: Verify HIGH-confidence rename candidates
3. **Priority 3**: Review source-changed matched keys for translation updates
4. **Priority 4**: Translate missing keys (source-only)
5. **Priority 5**: Analyze Vietnamese-only keys for obsolescence
6. **Do not**: Automatically synchronize without manual review of above items

## Report Files

All reports in `reports/full_key_audit/`:
- 01_FILE_CLASSIFICATION.csv
- 02_MISSING_KEYS.csv
- 03_EXTRA_KEYS.csv
- 04_RENAMED_REPLACED_CANDIDATES.csv
- 05_TECHNICAL_MISMATCHES.csv
- 06_MANUAL_REVIEW_QUEUE.csv
- 07_SYNC_RECOMMENDATIONS.md
- audit_manifest.json
