# EU5VH-COMMISSION-TI-001 — Overlap / Gap Analysis

**Commission:** EU5VH-COMMISSION-TI-001  
**Approved Baseline:** `57160176220041748b8f854d7fb1865f92b843ef` (Merge PR #3: Technical Integrity Corpus v0.2)  
**Working Branch:** `docs/technical-integrity-foundation-v0.1`  
**Analysis Date:** 2026-12-31

---

## 1. Baseline Verification

| Check | Result |
|---|---|
| Approved baseline SHA exists in repo | ✅ Yes (`57160176220041748b8f854d7fb1865f92b843ef`) |
| Local `main` points to approved baseline | ❌ **No** — Local `main` is at `a14427c2652454f8aa5394ec22aa91163ed1184b` (corrupted history, only initial commit as parent) |
| Remote `origin/main` points to approved baseline | ❌ **No** — Remote `origin/main` is at `55bf47b` (approve repository governance v0.1), which is an ancestor of the approved baseline |
| Approved baseline on any branch | ❌ **No** — The approved baseline commit is not referenced by any local or remote branch |

**Finding:** The approved baseline commit exists in the object database but is not currently on any branch. Local `main` has a corrupted history. The Project Owner authorized using the approved baseline SHA directly.

**Action:** Working branch `docs/technical-integrity-foundation-v0.1` created from the approved baseline commit `57160176220041748b8f854d7fb1865f92b843ef`.

---

## 2. Existing Artifacts Inventory (at Approved Baseline)

| Artifact | Path | Status | Notes |
|---|---|---|---|
| **EU5_LOCALIZATION_GRAMMAR_EVIDENCE.md** | `documentation/technical-integrity/EU5_LOCALIZATION_GRAMMAR_EVIDENCE.md` | **DRAFT** | Evidence ID: `EU5VH-GRAMMAR-EVIDENCE-001`. Source-grounded grammar evidence for v1.4.10. 584 files, 253,404 entries. |
| **EU5_V1.4.10_SOURCE_MANIFEST.json** | `documentation/technical-integrity/EU5_V1.4.10_SOURCE_MANIFEST.json` | **Approved** | Manifest ID: `EU5VH-MANIFEST-001`. 584 files, source_root=`source/`. Pinned source commit `a14427c2652454f8aa5394ec22aa91163ed1184b` (note: this is the source commit, not the repo main). |
| **INDEPENDENT_AUDIT_FINDINGS_AND_CORRECTION_SPEC_v0.1.md** | `documentation/technical-integrity/INDEPENDENT_AUDIT_FINDINGS_AND_CORRECTION_SPEC_v0.1.md` | **Draft/Spec** | Defines the Full Key Audit mismatch categories and counts. References 7 mismatch categories with candidate counts. |
| **TEST_CORPUS_v0.2_PROPOSAL.md** | `documentation/technical-integrity/TEST_CORPUS_v0.2_PROPOSAL.md` | **DRAFT — PROPOSED** | Corpus ID: `EU5VH-TECH-CORPUS-001` v0.2. Extends v0.1 with 28 new fixtures (49 total). |
| **test_cases_v0.2.json** | `documentation/technical-integrity/test_cases_v0.2.json` | **DRAFT — PROPOSED** | 49 fixtures across 11 categories. 21 preserved v0.1 + 28 new. Classifications: EXECUTABLE (20), EVIDENCE_ONLY (8), v0.1 retained (21). Expected outcomes: PASS (29), REVIEW_REQUIRED (7), FAIL (11), DETECT (2). |
| **scan_grammar_evidence_v0_1.py** | `tests/scan_grammar_evidence_v0_1.py` | **Implemented** | Source survey scanner. Emits deterministic JSON statistics. Not a game-parser validator. |
| **validate_corpus_v0_2.py** | `tests/validate_corpus_v0_2.py` | **Implemented** | Corpus validator: schema, v0.1 baseline preservation, token assertions, source reference validation. |
| **eu5_localization_source_scan_f00d85d.json** | `documentation/technical-integrity/evidence/eu5_localization_source_scan_f00d85d.json` | **Evidence** | Raw scanner output (358 KB). |

---

## 3. Existing Foundation Branch Artifacts (Remote `origin/docs/technical-integrity-foundation-v0.1` at `8546775`)

| Artifact | Path | Status | Notes |
|---|---|---|---|
| **TECHNICAL_INTEGRITY_REVIEW_SPEC.md** | `documentation/technical-integrity/TECHNICAL_INTEGRITY_REVIEW_SPEC.md` | **APPROVED** | Document ID: `EU5VH-TECH-001` v0.1. Approved by Project Owner 2026-12-31. Defines mismatch taxonomy (7 categories), severity model (4 levels), review lifecycle, automation requirements. |
| **TEST_CORPUS.md** | `documentation/technical-integrity/TEST_CORPUS.md` | **DRAFT — BASELINE FOR VALIDATOR DEVELOPMENT** | Corpus ID: `EU5VH-TECH-CORPUS-001` v0.1. 21 synthetic fixtures (SCOPE-001 to ESCQUOTE-003). Fixture data: `test_cases.json`. |
| **test_cases.json** | `documentation/technical-integrity/test_cases.json` | **v0.1 Corpus Data** | 21 fixtures covering 7 categories. Expected: PASS, REVIEW_REQUIRED, FAIL, DETECT. |

**Critical Conflict:** The remote foundation branch `8546775` is based on the **wrong baseline** (`a14427c` — the corrupted local main). Its artifacts reference a different history than the approved baseline. The `TECHNICAL_INTEGRITY_REVIEW_SPEC.md` is APPROVED but was approved on the wrong baseline.

---

## 4. Required Deliverables vs. Existing State

| Required Deliverable | Exists at Approved Baseline? | Exists at Remote Foundation Branch? | Gap Analysis |
|---|---|---|---|
| **TECHNICAL_INTEGRITY_REVIEW_SPEC.md** | ❌ No | ✅ **APPROVED** (but on wrong baseline) | **REUSE with rebase** — The approved spec must be carried forward to the correct baseline. Content is valid; only provenance needs correction. |
| **MISMATCH_CLASSIFICATION_SPEC.md** | ❌ No | ❌ No | **CREATE NEW** — Detailed classification rules for 7 mismatch categories with 4 outcomes (Confirmed Defect, Potential Defect, Valid Difference, Insufficient Evidence) and 4 severity levels. Must be compatible with `EU5VH-TECH-001 v0.1`. |
| **MISMATCH_CLASSIFICATION.csv** | ❌ No | ❌ No | **CREATE NEW** — Machine-readable classification rules table. One row per core category × outcome combination (7 × 4 = 28 core rules) with decision criteria, evidence requirements, and severity mapping. `FORMAT_DIRECTIVE` is a subtype of `FORMAT_TAG`, not a separate core category. |
| **CRITICAL_REVIEW_QUEUE.csv** | ❌ No | ❌ No | **CREATE NEW** — Prioritized queue structure for potentially destructive mismatches from the Full Key Audit (3,195 Scope, 1,422 Quote, 830 Dollar, 609 Format, 188 Newline, 53 Icon, 3 Escaped Quote). 17 traceability fields including `provenance` to distinguish ILLUSTRATIVE/SYNTHETIC/AUDIT_FINDING. Template populated with 7 illustrative records (one per core category); full population requires Full Key Audit data. |
| **CLASSIFICATION_REPORT.md** | ❌ No | ❌ No | **CREATE NEW** — Summary report documenting classification decisions, severity assignments, traceability to audit evidence, and unresolved items. |

---

## 5. Mismatch Category Coverage

The commission requires coverage of 7 core mismatch categories from the Full Key Audit. `FORMAT_DIRECTIVE` is a syntactic subtype of `FORMAT_TAG` and not an eighth core category.

| Category | Audit Candidates | Required Invariant (per `EU5VH-TECH-001 v0.1`) | Default Severity |
|---|---:|---|---|
| 1. **Scope / Variable** | 3,195 | Preserve every bracketed scope/variable token exactly; movement permitted, mutation not. | HIGH; CRITICAL when parser structure or required semantics broken |
| 2. **Quote Structure** | 1,422 | Preserve valid string boundaries and quote structure; escaped quotes must remain correctly escaped. | CRITICAL |
| 3. **Dollar Placeholders** | 830 | Preserve placeholder identifiers and modifiers inside `$...$`; ordering may change where semantics permit. | HIGH; CRITICAL when parsing or required substitution broken |
| 4. **Formatting Tags** | 609 | Preserve tag syntax, boundaries and nesting; visible text inside tag may be translated where supported. | HIGH; CRITICAL when syntax broken |
| 5. **Newlines** | 188 | Preserve intentional newline structure unless documented layout rule permits difference. | MEDIUM; HIGH when UI structure/meaning affected |
| 6. **Icons** | 53 | Preserve icon tokens such as `@gold!` exactly. | MEDIUM; HIGH when gameplay info affected |
| 7. **Escaped Quotes** | 3 | Preserve escape sequences and string semantics. | HIGH; CRITICAL when containing string becomes invalid |

**Corpus Coverage (v0.2 Proposed):**
- SCOPE_OR_VARIABLE: 8 fixtures
- QUOTE_STRUCTURE: 6 fixtures
- DOLLAR_PLACEHOLDER: 6 fixtures
- FORMAT_TAG: 7 fixtures (+1 FORMAT_DIRECTIVE subtype fixture)
- NEWLINE: 5 fixtures
- ICON: 6 fixtures
- ESCAPED_QUOTE: 3 fixtures
- KEY_STRUCTURE: 3 fixtures (additional corpus category)
- ENCODING: 2 fixtures (additional corpus category)
- DUPLICATE_KEY: 2 fixtures (additional corpus category)

All 7 core required categories have fixture coverage in the proposed v0.2 corpus. `FORMAT_DIRECTIVE` is covered as a subtype test case under `FORMAT_TAG`.

---

## 6. Classification Outcome Framework

The commission requires 4 classification outcomes:

| Outcome | Definition |
|---|---|
| **Confirmed Defect** | Clear invariant violation with sufficient evidence (e.g., missing closing delimiter, mutated token identifier, broken syntax). |
| **Potential Defect — Manual Review Required** | Evidence suggests a defect but semantic/contextual confirmation needed (e.g., token moved, newline position changed, placeholder reordered). |
| **Valid Source / Localization Difference** | Difference is legitimate (e.g., Vietnamese word order requires token movement, translated visible text inside formatting tag, documented layout rule). |
| **Insufficient Evidence** | Source evidence does not establish parser behavior or semantic equivalence (e.g., unsupported syntax, runtime-dependent behavior, ambiguous quote convention). |

**Severity Levels (from `EU5VH-TECH-001 v0.1`):**
- **CRITICAL** — Confirmed/strongly indicated risk of parser failure, crash, invalid string structure, loss of essential runtime substitution.
- **HIGH** — Dynamic behavior, displayed information, or gameplay meaning may be incorrect.
- **MEDIUM** — Layout, readability, or non-critical display behavior may be affected.
- **LOW** — Difference verified as harmless under target version and context.

**Rule:** Severity and confidence are independent dimensions. Store both independently.

---

## 7. Traceability Requirements for Critical Review Queue

Each queue entry must retain 17 core fields plus `provenance` (18 total):

| Field | Source |
|---|---|
| `issue_id` | Generated sequential ID |
| `file_path` | Full Key Audit source file |
| `localization_key` | Full Key Audit key |
| `source_version` | EU5 v1.4.10 (pinned commit `a14427c2652454f8aa5394ec22aa91163ed1184b`) |
| `issue_type` | One of 7 core mismatch categories |
| `severity` | CRITICAL / HIGH / MEDIUM / LOW |
| `confidence` | HIGH / MEDIUM / LOW (independent of severity) |
| `source_value` | Exact source string from audit |
| `vietnamese_value` | Exact Vietnamese string from audit |
| `detected_difference` | Summary of mismatch |
| `classification` | One of 4 outcomes |
| `classification_rationale` | Evidence-based justification |
| `review_status` | PENDING_REVIEW / APPROVED / REJECTED / DEFERRED |
| `reviewer` | Assigned reviewer |
| `evidence_refs` | Links to audit evidence (file, line, scanner output) |
| `created_at` | Creation timestamp |
| `updated_at` | Last update timestamp |
| `provenance` | Record origin: ILLUSTRATIVE / SYNTHETIC / AUDIT_FINDING |

---

## 8. Decisions and Rationale

| Decision | Rationale |
|---|---|
| **Rebase `TECHNICAL_INTEGRITY_REVIEW_SPEC.md` from remote foundation branch** | The spec is APPROVED and technically sound. Only its provenance (baseline commit) is wrong. We will copy the content to the correct baseline and note the rebase. |
| **Create `MISMATCH_CLASSIFICATION_SPEC.md` as new document** | No existing artifact provides the detailed classification rules matrix (category × outcome × severity × evidence). The `INDEPENDENT_AUDIT_FINDINGS_AND_CORRECTION_SPEC_v0.1.md` describes audit findings but not classification rules. |
| **Create `MISMATCH_CLASSIFICATION.csv` as machine-readable rules** | Enables automated tooling and consistent human review. Maps directly to the spec. 28 core rules (7 categories × 4 outcomes); `FORMAT_DIRECTIVE` documented as subtype of `FORMAT_TAG`. |
| **Create `CRITICAL_REVIEW_QUEUE.csv` as illustrative template** | The Full Key Audit (referenced in `EU5VH-TECH-001 v0.1`) provides candidate counts but not individual findings. We create a template queue structure with 17 traceability fields (including `provenance`), populated with 7 explicitly labeled ILLUSTRATIVE records (one per core category). Full population requires audit data (not available in repo). |
| **Create `CLASSIFICATION_REPORT.md` as summary** | Documents the classification framework, severity model, and any decisions made during Foundation creation. |
| **Do not modify `test_cases_v0.2.json` or `TEST_CORPUS_v0.2_PROPOSAL.md`** | These are DRAFT — PROPOSED at the approved baseline. The commission prohibits changing the approved corpus baseline. The v0.1 corpus on the foundation branch is separate (synthetic, 21 fixtures). |
| **Do not modify `scan_grammar_evidence_v0_1.py` or `validate_corpus_v0_2.py`** | These are implemented tools at the approved baseline. Commission prohibits implementing a production validator. |
| **Taxonomy correction: FORMAT_DIRECTIVE as FORMAT_TAG subtype** | Commission defines 7 core categories; directive is syntactic subtype, not an 8th core category. Applied per TI-IR-01. |
| **Rule count reconciliation: 28 core rules** | Removed 4 FORMAT_DIRECTIVE core-category rules from CSV; added subtype documentation in spec. Applied per TI-IR-02. |
| **Queue schema: 17 fields with provenance** | Added `provenance` field to distinguish ILLUSTRATIVE/SYNTHETIC/AUDIT_FINDING; corrected field count from 16 to 17. Applied per TI-IR-03. |
| **Queue records: 7 illustrative, explicitly labeled** | Removed KEY_STRUCTURE (non-core); fixed 5 identical source/target records; all records now `provenance=ILLUSTRATIVE`. Applied per TI-IR-04, TI-IR-05. |

---

## 9. Unresolved Dependencies

| Dependency | Status | Impact |
|---|---|---|
| **Full Key Audit individual findings data** | Not in repository | `CRITICAL_REVIEW_QUEUE.csv` can only be created as a template with traceability structure; actual population requires the audit data (referenced in `EU5VH-TECH-001 v0.1` as "Full Key Audit report dated 2026-12-31"). |
| **`INDEPENDENT_AUDIT_FINDINGS_AND_CORRECTION_SPEC_v0.1.md` relationship** | Exists at approved baseline | Describes audit methodology and candidate counts. Must be referenced but not duplicated. |
| **Remote foundation branch on wrong baseline** | `8546775` based on `a14427c` | The APPROVED `TECHNICAL_INTEGRITY_REVIEW_SPEC.md` must be carried forward; the remote branch will need reconciliation separately (out of scope). |
| **Source commit vs. repo main discrepancy** | Source commit `a14427c...` pinned in manifest; repo main corrupted | Documented in manifest and evidence. No action required for Foundation. |

---

## 10. Compliance Checklist

| Requirement | Status |
|---|---|
| Baseline verified | ✅ Approved baseline commit exists; working branch created from it |
| Existing artifacts inventoried | ✅ 8 artifacts at approved baseline + 3 on remote foundation branch |
| Duplicate documentation avoided | ✅ Reusing `TECHNICAL_INTEGRITY_REVIEW_SPEC.md` (with provenance note); not recreating corpus or validators |
| 7 mismatch categories covered | ✅ All 7 core categories have classification rules; FORMAT_DIRECTIVE as subtype documented |
| Severity definitions operational | ✅ Defined in `EU5VH-TECH-001 v0.1`; extended in classification spec |
| Critical Review Queue traceable | ⚠️ Illustrative template only — 7 records with `provenance=ILLUSTRATIVE`; audit data not available for population |
| Acceptance criteria independently evaluable | ✅ Will be documented in `CLASSIFICATION_REPORT.md` |
| Compatibility with Grammar Evidence and Corpus | ✅ Classification spec references `EU5VH-GRAMMAR-EVIDENCE-001` and `EU5VH-TECH-CORPUS-001` |
| No localization `.yml`, DATA-001, DATA-002, or approved corpus modified | ✅ Confirmed — only creating new documentation in `documentation/technical-integrity/` |

---

## 11. Next Steps

1. Copy `TECHNICAL_INTEGRITY_REVIEW_SPEC.md` from remote foundation branch to working branch (with provenance note).
2. Create `MISMATCH_CLASSIFICATION_SPEC.md` with detailed classification rules.
3. Create `MISMATCH_CLASSIFICATION.csv` as machine-readable rule table.
4. Create `CRITICAL_REVIEW_QUEUE.csv` template with traceability fields.
5. Create `CLASSIFICATION_REPORT.md` summarizing the Foundation.
6. Run consistency checks.
7. Commit and push to `docs/technical-integrity-foundation-v0.1`.
