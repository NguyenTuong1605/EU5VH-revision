# EU5VH — Classification Report

- Document ID: `EU5VH-TECH-003`
- Version: `0.1`
- Status: **DRAFT**
- Workstream: A — Technical Integrity
- Commission: `EU5VH-COMMISSION-TI-001`
- Approved Baseline: `57160176220041748b8f854d7fb1865f92b843ef` (Merge PR #3: Technical Integrity Corpus v0.2)
- Working Branch: `docs/technical-integrity-foundation-v0.1`
- Date: 2026-12-31

---

## 1. Executive Summary

This report documents the Technical Integrity Foundation classification framework created under Commission `EU5VH-COMMISSION-TI-001`. The Foundation establishes:

1. **Mismatch Classification Specification** (`MISMATCH_CLASSIFICATION_SPEC.md`) — detailed rules for classifying findings across 7 mismatch categories into 4 outcomes with independent severity/confidence.
2. **Machine-Readable Classification Rules** (`MISMATCH_CLASSIFICATION.csv`) — decision matrix for automated triage and consistent human review.
3. **Critical Review Queue Template** (`CRITICAL_REVIEW_QUEUE.csv`) — traceable queue structure for prioritized review of potentially destructive mismatches.
4. **Rebased Review Specification** (`TECHNICAL_INTEGRITY_REVIEW_SPEC.md`) — the approved `EU5VH-TECH-001 v0.1` carried forward to the correct baseline with provenance note.

All artifacts are compatible with the existing Grammar Evidence (`EU5VH-GRAMMAR-EVIDENCE-001`), proposed Test Corpus v0.2 (`EU5VH-TECH-CORPUS-001`), and Source Manifest (`EU5VH-MANIFEST-001`).

---

## 2. Baseline and Provenance

| Item | Value |
|---|---|
| Approved Baseline Commit | `57160176220041748b8f854d7fb1865f92b843ef` |
| Baseline Description | Merge PR #3: Technical Integrity Corpus v0.2 |
| Source Commit (pinned in manifest) | `a14427c2652454f8aa5394ec22aa91163ed1184b` |
| Source Root | `source/` (584 files, 253,404 entries) |
| Vietnamese Localization Baseline | v1.2.4 (per `EU5VH-TECH-001 v0.1`) |

**Provenance Issue:** The originally approved `TECHNICAL_INTEGRITY_REVIEW_SPEC.md` (Document ID `EU5VH-TECH-001`) existed on remote branch `docs/technical-integrity-foundation-v0.1` at commit `8546775`, which was based on an incorrect baseline (`a14427c` — a commit with only initial commit as parent). This Foundation rebases that approved specification to the correct approved baseline. Content is unchanged; only baseline provenance is corrected.

---

## 3. Artifact Inventory

### 3.1 Foundation Artifacts (Created/Rebased in This Commission)

| Artifact | Path | Status | Description |
|---|---|---|---|
| Technical Integrity Review Spec | `documentation/technical-integrity/TECHNICAL_INTEGRITY_REVIEW_SPEC.md` | **APPROVED (rebased)** | Governing spec `EU5VH-TECH-001 v0.1`; mismatch taxonomy, severity model, review lifecycle. |
| Mismatch Classification Spec | `documentation/technical-integrity/MISMATCH_CLASSIFICATION_SPEC.md` | **DRAFT** | Detailed classification rules (7 core categories × 4 outcomes; FORMAT_DIRECTIVE as subtype of FORMAT_TAG). |
| Mismatch Classification Rules | `documentation/technical-integrity/MISMATCH_CLASSIFICATION.csv` | **DRAFT** | Machine-readable decision matrix (28 core rules: 7 categories × 4 outcomes). |
| Critical Review Queue | `documentation/technical-integrity/CRITICAL_REVIEW_QUEUE.csv` | **DRAFT (illustrative template)** | Traceable queue structure with 17 fields, 7 illustrative records (one per core category); explicitly labeled ILLUSTRATIVE. Full Key Audit data unavailable for population. |
| Classification Report | `documentation/technical-integrity/CLASSIFICATION_REPORT.md` | **DRAFT** | This document. |
| Overlap/Gap Analysis | `documentation/technical-integrity/OVERLAP_GAP_ANALYSIS.md` | **DRAFT** | Preflight analysis of existing vs. required artifacts. |

### 3.2 Existing Baseline Artifacts (At Approved Baseline)

| Artifact | Path | Status | Description |
|---|---|---|---|
| Grammar Evidence | `documentation/technical-integrity/EU5_LOCALIZATION_GRAMMAR_EVIDENCE.md` | DRAFT | `EU5VH-GRAMMAR-EVIDENCE-001` — source-grounded token/structure evidence. |
| Source Manifest | `documentation/technical-integrity/EU5_V1.4.10_SOURCE_MANIFEST.json` | Approved | `EU5VH-MANIFEST-001` — 584 files, SHA-256 per file. |
| Audit Findings Spec | `documentation/technical-integrity/INDEPENDENT_AUDIT_FINDINGS_AND_CORRECTION_SPEC_v0.1.md` | Draft | Full Key Audit methodology and candidate counts (3,195 Scope, 1,422 Quote, etc.). |
| Test Corpus Proposal | `documentation/technical-integrity/TEST_CORPUS_v0.2_PROPOSAL.md` | DRAFT — PROPOSED | `EU5VH-TECH-CORPUS-001 v0.2` — 49 fixtures, 11 categories. |
| Test Corpus Data | `documentation/technical-integrity/test_cases_v0.2.json` | DRAFT — PROPOSED | 49 fixtures (21 v0.1 preserved + 28 new). |
| Grammar Scanner | `tests/scan_grammar_evidence_v0_1.py` | Implemented | Source survey scanner (not a game-parser validator). |
| Corpus Validator | `tests/validate_corpus_v0_2.py` | Implemented | Schema, baseline preservation, token assertions, source reference validation. |

---

## 4. Classification Framework Summary

### 4.1 Seven Core Mismatch Categories (from Full Key Audit)

The Commission defines seven core categories. `FORMAT_DIRECTIVE` is a syntactic subtype of `FORMAT_TAG` (see `MISMATCH_CLASSIFICATION_SPEC.md` §4.4.1) and is not an eighth core category.

| Category | Audit Candidates | Corpus Fixtures (v0.2) | Default Severity |
|---|---:|---:|---|
| SCOPE_OR_VARIABLE | 3,195 | 8 | HIGH / CRITICAL |
| QUOTE_STRUCTURE | 1,422 | 6 | CRITICAL |
| DOLLAR_PLACEHOLDER | 830 | 6 | HIGH / CRITICAL |
| FORMAT_TAG | 609 | 7 (+1 directive subtype) | HIGH / CRITICAL |
| NEWLINE | 188 | 5 | MEDIUM / HIGH |
| ICON | 53 | 6 | MEDIUM / HIGH |
| ESCAPED_QUOTE | 3 | 3 | HIGH / CRITICAL |
| **Total (7 core)** | **6,300** | **41** | — |

*Note: Corpus v0.2 includes 1 `FORMAT_DIRECTIVE` fixture as a subtype test case; KEY_STRUCTURE (3), ENCODING (2), DUPLICATE_KEY (2) are additional corpus categories not in the 7 core audit categories.*

### 4.2 Four Classification Outcomes

| Outcome | Code | Typical Use |
|---|---|---|
| Confirmed Defect | `CONFIRMED_DEFECT` | Clear invariant violation (mutated token, broken syntax, missing delimiter). |
| Potential Defect | `POTENTIAL_DEFECT` | Evidence suggests defect but semantic confirmation needed (moved token, reordered placeholder). |
| Valid Difference | `VALID_DIFFERENCE` | Legitimate localization difference (grammar-driven reordering, translated visible text). |
| Insufficient Evidence | `INSUFFICIENT_EVIDENCE` | Parser behavior unknown, runtime-dependent, unsupported syntax. |

### 4.3 Severity Model (Independent of Confidence)

| Severity | Handling |
|---|---|
| `CRITICAL` | Block release; resolve and validate before proceeding. |
| `HIGH` | Mandatory human review before release. |
| `MEDIUM` | Classify and resolve or explicitly defer. |
| `LOW` | Record rationale; no correction required. |

**Independence Rule:** Severity ≠ Confidence. A `CRITICAL` finding can have `LOW` confidence (strong risk indication, uncertain evidence). Both dimensions recorded independently.

---

## 5. Critical Review Queue

### 5.1 Queue Structure

The `CRITICAL_REVIEW_QUEUE.csv` template contains 18 traceability fields (17 core fields + `provenance`):

| Field | Purpose |
|---|---|
| `issue_id` | Sequential identifier (TI-XXXX) |
| `file_path` | Source file from manifest |
| `localization_key` | Exact key from audit |
| `source_version` | EU5 v1.4.10 pinned commit |
| `issue_type` | One of 7 core mismatch categories |
| `severity` | CRITICAL / HIGH / MEDIUM / LOW |
| `confidence` | HIGH / MEDIUM / LOW (independent) |
| `source_value` | Exact source string (full key: value line) |
| `vietnamese_value` | Exact Vietnamese string (full key: value line) |
| `detected_difference` | Summary of mismatch |
| `classification` | One of 4 outcomes |
| `classification_rationale` | Evidence-based justification |
| `review_status` | PENDING_REVIEW / APPROVED / REJECTED / DEFERRED |
| `reviewer` | Assigned reviewer |
| `evidence_refs` | Links to grammar evidence, scanner output |
| `created_at` | Creation timestamp |
| `updated_at` | Last update timestamp |
| `provenance` | Record origin: ILLUSTRATIVE / SYNTHETIC / AUDIT_FINDING |

### 5.2 Population Status

| Status | Count | Note |
|---|---|---|
| Illustrative records (correction pass) | 7 | One per core category; explicitly labeled `provenance=ILLUSTRATIVE` |
| Synthetic test records | 0 | Corpus fixtures are separate (`test_cases_v0.2.json`) |
| Verified audit findings | 0 | Full Key Audit individual records not in repository |
| **Required for production** | **~6,300** | From Full Key Audit (3,195 + 1,422 + 830 + 609 + 188 + 53 + 3) |

**Limitation:** The Full Key Audit individual findings (referenced in `EU5VH-TECH-001 v0.1` as "Full Key Audit report dated 2026-12-31") are not available in this repository. The queue contains only explicitly labeled illustrative examples derived from grammar evidence, not audit findings. All records have `provenance=ILLUSTRATIVE` and do not claim audit provenance.

### 5.3 Priority Ordering (Per `EU5VH-TECH-001 v0.1`)

1. **QUOTE_STRUCTURE** (1,422 candidates, CRITICAL default) — parser failure risk.
2. **SCOPE_OR_VARIABLE** (3,195 candidates, HIGH/CRITICAL) — runtime substitution loss.
3. **ESCAPED_QUOTE** (3 candidates, HIGH/CRITICAL) — string validity.
4. **DOLLAR_PLACEHOLDER** (830 candidates, HIGH/CRITICAL) — substitution breakage.
5. **FORMAT_TAG** (609 candidates, HIGH/CRITICAL) — syntax/nesting breakage.
6. **ICON** (53 candidates, MEDIUM/HIGH) — gameplay information.
7. **NEWLINE** (188 candidates, MEDIUM/HIGH) — UI structure.

---

## 6. Compatibility Verification

### 6.1 With `EU5VH-TECH-001 v0.1` (Review Spec)

| Spec Element | Classification Framework Alignment |
|---|---|
| 7 mismatch categories | ✅ All 7 covered with detailed rules |
| Severity model (4 levels) | ✅ Adopted unchanged; independence rule documented |
| Review lifecycle | ✅ CLASSIFIED → PENDING_REVIEW integration defined |
| Automation requirements | ✅ Classification rules enable automated triage |
| Token patterns | ✅ Referenced from Grammar Evidence |

### 6.2 With `EU5VH-GRAMMAR-EVIDENCE-001` (Grammar Evidence)

| Evidence Element | Classification Framework Alignment |
|---|---|
| Token patterns (scope, dollar, tag, icon, escape, newline) | ✅ Referenced in classification criteria |
| Quote/escaping conventions | ✅ Basis for QUOTE_STRUCTURE and ESCAPED_QUOTE rules |
| Key structure (apostrophes, no numeric markers) | ✅ Referenced in KEY_STRUCTURE handling |
| Unverified parser behaviors | ✅ Mapped to INSUFFICIENT_EVIDENCE default |

### 6.3 With `EU5VH-TECH-CORPUS-001 v0.2` (Test Corpus)

| Corpus Element | Classification Framework Alignment |
|---|---|
| 49 fixtures across 11 categories | ✅ All 7 core categories have fixture coverage |
| Expected outcomes (PASS/FAIL/DETECT/REVIEW_REQUIRED) | ✅ Mapped to classification outcomes in spec §7 |
| Source evidence references | ✅ Classification requires equivalent traceability |
| v0.1 baseline preservation | ✅ Classification rules don't modify corpus |

### 6.4 With Source Manifest

| Manifest Element | Classification Framework Alignment |
|---|---|
| 584 files, SHA-256 per file | ✅ Queue `file_path` traces to manifest |
| Source commit pinned | ✅ Queue `source_version` references pinned commit |
| Source root `source/` | ✅ All paths relative to manifest root |

---

## 7. Acceptance Criteria Evaluation

| Criterion (from Commission) | Status | Evidence |
|---|---|---|
| Baseline verified | ✅ | Approved baseline commit exists; working branch created from it |
| Existing artifacts inventoried | ✅ | `OVERLAP_GAP_ANALYSIS.md` documents 8 baseline + 3 foundation artifacts |
| Duplicate documentation avoided | ✅ | Reused `TECHNICAL_INTEGRITY_REVIEW_SPEC.md` with provenance; didn't recreate corpus/validators |
| 7 mismatch categories have explicit classification rules | ✅ | `MISMATCH_CLASSIFICATION_SPEC.md` §4 (7 core + 1 subtype table); `MISMATCH_CLASSIFICATION.csv` (28 core rules: 7 × 4) |
| Severity definitions operational and unambiguous | ✅ | Adopted from `EU5VH-TECH-001`; independence rule documented; default severity per category |
| Critical Review Queue traceable to source evidence | ⚠️ **Illustrative template only** | Queue structure defined with 17 traceability fields; 7 illustrative rows (one per core category); full population requires audit data |
| Acceptance criteria independently evaluable | ✅ | Classification rules are decision tables; severity/confidence independent; traceability fields defined |
| Compatibility with Grammar Evidence and Corpus demonstrated | ✅ | §6 documents alignment with each existing artifact |
| No localization `.yml`, DATA-001, DATA-002, or approved corpus modified | ✅ | Confirmed — only new documentation in `documentation/technical-integrity/` |

---

## 8. Unresolved Issues and Limitations

| Issue | Impact | Mitigation |
|---|---|---|
| **Full Key Audit data not in repo** | `CRITICAL_REVIEW_QUEUE.csv` cannot be fully populated (~6,300 findings) | Template ready; population requires audit data import (separate commission) |
| **Remote foundation branch on wrong baseline** | `TECHNICAL_INTEGRITY_REVIEW_SPEC.md` exists on `origin/docs/technical-integrity-foundation-v0.1` at `8546775` (based on `a14427c`) | Rebased to correct baseline in this commission; remote branch reconciliation out of scope |
| **Corpus v0.2 is PROPOSED** | Classification rules reference proposed (not approved) corpus | Rules align with v0.2 but don't depend on its approval; v0.1 corpus also compatible |
| **Grammar Evidence is DRAFT** | Some parser behaviors marked `Unverified` | Classification defaults to conservative severity for unverified behaviors |
| **Vietnamese baseline v1.2.4 not independently verified** | Reference baseline for audit not confirmed | Noted in `EU5VH-TECH-001`; verification out of scope |
| **No automated classifier implemented** | Commission prohibits production validator | Classification rules are human-decision criteria; automation would be separate commission |
| **Local `main` corrupted** | Repository state inconsistent | Documented in gap analysis; working branch uses correct baseline |

---

## 9. Technical Decisions Log

| Decision | Rationale | Document |
|---|---|---|
| Rebase `TECHNICAL_INTEGRITY_REVIEW_SPEC.md` from remote foundation branch | Approved content; only provenance wrong | `OVERLAP_GAP_ANALYSIS.md` §8; `TECHNICAL_INTEGRITY_REVIEW_SPEC.md` provenance note |
| Create `MISMATCH_CLASSIFICATION_SPEC.md` as new document | No existing artifact provides classification rules matrix | `OVERLAP_GAP_ANALYSIS.md` §8 |
| Create `MISMATCH_CLASSIFICATION.csv` as machine-readable rules | Enables automated triage and consistent review | `OVERLAP_GAP_ANALYSIS.md` §8 |
| Create `CRITICAL_REVIEW_QUEUE.csv` as illustrative template | Audit individual findings not available | `OVERLAP_GAP_ANALYSIS.md` §9; `CLASSIFICATION_REPORT.md` §5.2 |
| Taxonomy correction: FORMAT_DIRECTIVE as FORMAT_TAG subtype | Commission defines 7 core categories; directive is syntactic subtype | TI-IR-01; `MISMATCH_CLASSIFICATION_SPEC.md` §4.4.1 |
| Rule count reconciliation: 28 core rules (7×4) | Removed 4 FORMAT_DIRECTIVE core-category rules | TI-IR-02; `MISMATCH_CLASSIFICATION.csv` now 28 rows |
| Queue field count: 17 fields (16 core + provenance) | Added provenance field; documented actual count | TI-IR-03; `CRITICAL_REVIEW_QUEUE.csv` header |
| Queue records: 7 illustrative (one per core category) | Removed KEY_STRUCTURE (non-core); fixed identical source/target labels | TI-IR-04, TI-IR-05; `CRITICAL_REVIEW_QUEUE.csv` all ILLUSTRATIVE |
| Do not modify `test_cases_v0.2.json` or corpus proposal | Commission prohibits changing approved corpus baseline | `OVERLAP_GAP_ANALYSIS.md` §8 |
| Do not modify scanner/validator scripts | Commission prohibits production validator implementation | `OVERLAP_GAP_ANALYSIS.md` §8 |
| Severity and confidence independent | Required by `EU5VH-TECH-001 v0.1` §4 | `MISMATCH_CLASSIFICATION_SPEC.md` §3 |

---

## 10. Validation and Consistency Checks Performed

| Check | Result |
|---|---|
| Baseline commit exists in object database | ✅ `git cat-file -t 5716017...` → commit |
| Working branch created from approved baseline | ✅ `docs/technical-integrity-foundation-v0.1-correction-1` at `209acd2...` |
| All 7 mismatch categories covered in classification spec | ✅ §4.1–4.7 core + §4.4.1 subtype table |
| All 4 outcomes defined per category | ✅ 28 core category×outcome combinations |
| Severity model matches `EU5VH-TECH-001 v0.1` | ✅ Adopted unchanged |
| Classification rules reference Grammar Evidence patterns | ✅ Token patterns cited per category |
| Classification rules align with Corpus v0.2 fixtures | ✅ Mapping table in spec §7 |
| Queue template has all 18 traceability fields | ✅ `CRITICAL_REVIEW_QUEUE.csv` header (17 core + provenance) |
| No localization `.yml` files modified | ✅ Only `documentation/technical-integrity/` modified |
| No DATA-001/DATA-002 modified | ✅ Confirmed |
| No approved corpus baseline modified | ✅ `test_cases_v0.2.json` unchanged |
| File encoding consistent (UTF-8) | ✅ All new files written as UTF-8 |

---

## 11. Conclusion

The Technical Integrity Foundation classification framework is **complete as a specification and template** but **requires Full Key Audit data import for production use**.

**Execution Result: PASS WITH LIMITATIONS**

- ✅ All required deliverables created (5 documents + gap analysis)
- ✅ Classification rules comprehensive and compatible with existing artifacts
- ✅ Severity model operational and unambiguous
- ✅ Traceability structure defined and compatible with source manifest
- ⚠️ `CRITICAL_REVIEW_QUEUE.csv` is a template only — Full Key Audit data not available
- ⚠️ Remote foundation branch reconciliation needed separately
- ✅ No prohibited modifications made

**Next Steps (Out of Scope):**
1. Import Full Key Audit individual findings to populate `CRITICAL_REVIEW_QUEUE.csv`.
2. Reconcile remote `origin/docs/technical-integrity-foundation-v0.1` branch with correct baseline.
3. Project Owner review and approval of `MISMATCH_CLASSIFICATION_SPEC.md`, `MISMATCH_CLASSIFICATION.csv`, `CRITICAL_REVIEW_QUEUE.csv`, `CLASSIFICATION_REPORT.md`.
4. Separate commission for automated classifier implementation (if authorized).

---

## 12. File Manifest (This Commission)

| File | SHA-256 | Size | Status |
|---|---|---|---|
| `TECHNICAL_INTEGRITY_REVIEW_SPEC.md` | (rebased from `8546775`) | 20.9 KB | APPROVED (rebased) |
| `MISMATCH_CLASSIFICATION_SPEC.md` | (new) | ~18 KB | DRAFT |
| `MISMATCH_CLASSIFICATION.csv` | (new) | ~5 KB | DRAFT |
| `CRITICAL_REVIEW_QUEUE.csv` | (new) | ~3 KB | DRAFT (template) |
| `CLASSIFICATION_REPORT.md` | (new) | ~12 KB | DRAFT |
| `OVERLAP_GAP_ANALYSIS.md` | (new) | ~15 KB | DRAFT |

*SHA-256 values to be computed at commit time.*
