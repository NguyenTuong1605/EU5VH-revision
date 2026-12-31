# EU5VH Synchronization Recommendations

**Audit Date:** 2027-01-01T00:20:50.015697
**Source Baseline:** English v1.4.10 (D:\EU5VH\EU5VH-revision\source)
**Target:** Vietnamese v1.2.4 (D:\EU5VH\EU5VH-revision\Europa Universalis V Viet hoa)
**Commit:** 576b48bda660036453a518524054caaa74c581a8

## Summary

- Source files: 584
- Vietnamese files: 518
- Total source keys: 31183
- Total Vietnamese keys: 30455
- Matched keys: 30414
- Source-only (missing): 769
- Vietnamese-only (extra): 41
- Technical mismatches: 77
- Potential renames: 0

## Recommendations by Category

### 1. Safe Candidates for Synchronization
Keys that exist in both with identical source values (24186 keys). These can be safely synchronized as the Vietnamese translation already matches the source.

### 2. Candidates Requiring Manual Semantic Review
Keys with source value changes (6228 keys). The English source has changed since the Vietnamese translation was made. Each requires manual review to determine if the Vietnamese translation needs updating.

### 3. Candidates Requiring Technical Correction
Technical integrity mismatches (77 issues across 30414 matched keys). These must be corrected before or during synchronization to preserve game functionality.
Categories:
  - SCOPE_VARIABLE: 45
  - DOLLAR_PLACEHOLDER: 15
  - NEWLINE: 14
  - FORMAT_TAG: 2
  - ESCAPED_QUOTE: 1

### 4. Potentially Obsolete Entries
Vietnamese-only keys (41 keys). These may be from an older version, renamed keys, or deleted content. Each requires investigation before removal.

### 5. New Source Entries Requiring Translation
Source-only keys (769 keys). These are new keys in v1.4.10 that have no Vietnamese translation. All require new translation work.

### 6. Entries That Must Not Be Automatically Modified
- Keys with technical integrity mismatches (require manual fix)
- Potential renames (require verification)
- Vietnamese-only keys (require provenance analysis)
- Any key with ambiguous evidence

