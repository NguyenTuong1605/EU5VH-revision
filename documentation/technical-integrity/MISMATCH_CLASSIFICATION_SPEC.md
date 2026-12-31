# EU5VH — Mismatch Classification Specification

- Document ID: `EU5VH-TECH-002`
- Version: `0.1`
- Status: **DRAFT**
- Workstream: A — Technical Integrity
- Reference baseline: `EU5VH-TECH-001 v0.1` (Technical Integrity Review Specification)
- Approved baseline commit: `57160176220041748b8f854d7fb1865f92b843ef`
- Depends on: `EU5VH-GRAMMAR-EVIDENCE-001`, `EU5VH-TECH-CORPUS-001 v0.2`

## 1. Purpose

This specification defines the classification rules for the seven mismatch categories identified in the Full Key Audit and governed by `EU5VH-TECH-001 v0.1`. It establishes:

1. **Decision criteria** for each of the four classification outcomes per category.
2. **Evidence requirements** for each outcome.
3. **Severity mapping** rules independent of confidence.
4. **Traceability** requirements linking classification to source evidence.

This is a classification framework, not a defect database. It enables consistent human review and automated triage.

**Rule Count Convention:** This specification defines 28 core classification rules (7 core categories × 4 outcomes). The accompanying `MISMATCH_CLASSIFICATION.csv` implements these 28 rules. `FORMAT_DIRECTIVE` is a syntactic subtype of `FORMAT_TAG` and is not counted as an eighth core category.

**Provenance Labeling:** The `CRITICAL_REVIEW_QUEUE.csv` template includes a `provenance` field to distinguish ILLUSTRATIVE (derived from grammar evidence), SYNTHETIC (corpus test fixtures), and AUDIT_FINDING (Full Key Audit records) entries. All records in the current template are explicitly labeled `provenance=ILLUSTRATIVE` as the Full Key Audit individual findings are not available in this repository.

---

## 2. Classification Outcomes

Every mismatch finding must be assigned exactly one of these outcomes:

| Outcome Code | Label | Definition |
|---|---|---|
| `CONFIRMED_DEFECT` | Confirmed Defect | Clear invariant violation with sufficient evidence (e.g., missing closing delimiter, mutated token identifier, broken syntax that prevents parsing). |
| `POTENTIAL_DEFECT` | Potential Defect — Manual Review Required | Evidence suggests a defect but semantic/contextual confirmation needed (e.g., token moved, newline position changed, placeholder reordered). |
| `VALID_DIFFERENCE` | Valid Source / Localization Difference | Difference is legitimate (e.g., Vietnamese word order requires token movement, translated visible text inside formatting tag, documented layout rule). |
| `INSUFFICIENT_EVIDENCE` | Insufficient Evidence | Source evidence does not establish parser behavior or semantic equivalence (e.g., unsupported syntax, runtime-dependent behavior, ambiguous quote convention). |

**Rule:** `REVIEW_REQUIRED` from the corpus is a test expectation, not a classification outcome. Findings with corpus expectation `REVIEW_REQUIRED` typically map to `POTENTIAL_DEFECT` or `INSUFFICIENT_EVIDENCE` after human review.

---

## 3. Severity Model (from `EU5VH-TECH-001 v0.1`)

| Severity | Meaning | Required Handling |
|---|---|---|
| `CRITICAL` | Confirmed or strongly indicated risk of parser failure, crash, invalid string structure, or loss of essential runtime substitution. | Block release; resolve and validate before proceeding. |
| `HIGH` | Dynamic behavior, displayed information, or gameplay meaning may be incorrect. | Mandatory human review before release. |
| `MEDIUM` | Layout, readability, or non-critical display behavior may be affected. | Classify and resolve or explicitly defer. |
| `LOW` | Difference verified as harmless under target version and context. | Record rationale; no correction required. |

**Independence Rule:** Severity and confidence are independent dimensions. A finding can be `CRITICAL` severity with `LOW` confidence (strong indication of risk but uncertain evidence) or `LOW` severity with `HIGH` confidence (confirmed harmless). Both must be recorded.

---

## 4. Category-Specific Classification Rules

### 4.1 Scope / Variable (`SCOPE_OR_VARIABLE`)

**Invariant:** Preserve every bracketed scope/variable token exactly; movement is permitted, mutation is not.

**Token Pattern:** `\[[^\[\]\n]*\]` (complete token including brackets, dots, method calls, quoted arguments)

| Outcome | Criteria | Evidence Required | Default Severity |
|---|---|---|---|
| `CONFIRMED_DEFECT` | Token identifier mutated (method name changed, argument changed, case changed); token deleted entirely; extra token inserted that doesn't exist in source. | Side-by-side token lists showing exact difference; source evidence reference. | `CRITICAL` if parser structure broken; `HIGH` otherwise |
| `POTENTIAL_DEFECT` | Token moved to different position in string; token count matches but order differs; token appears in translated segment but semantic association unclear. | Position comparison; semantic context analysis; reviewer note on association. | `HIGH` |
| `VALID_DIFFERENCE` | Token moved for Vietnamese grammar (e.g., `[ROOT.GetName]` moved from subject to object position); token preserved exactly; semantic association verified by reviewer. | Reviewer rationale documenting semantic equivalence; position mapping. | `LOW` |
| `INSUFFICIENT_EVIDENCE` | Complex nested scope (e.g., `[ROOT.GetCountry.GetCapital.GetName]`) where parser behavior unknown; token in unsupported syntax context; runtime-dependent evaluation. | Reference to grammar evidence showing `REVIEW_REQUIRED` or `Unverified` status. | `MEDIUM` (conservative) |

**Special Cases:**
- Duplicate tokens in source: each occurrence must be accounted for in target.
- Token splitting/merging: `[A] [B]` → `[A.B]` is a mutation (CONFIRMED_DEFECT).
- Case sensitivity: tokens are case-sensitive exact matches.

---

### 4.2 Quote Structure (`QUOTE_STRUCTURE`)

**Invariant:** Preserve valid string boundaries and quote structure; escaped quotes must remain correctly escaped.

**Grammar Evidence (`EU5VH-GRAMMAR-EVIDENCE-001`):**
- All values are quoted strings on one physical line.
- Escaped quotes `\"` occur in 542 instances across 18 files.
- Literal `\n` occurs in 11,452 instances across 354 files.
- No physical multi-line quoted values observed.

| Outcome | Criteria | Evidence Required | Default Severity |
|---|---|---|---|
| `CONFIRMED_DEFECT` | Missing closing quote; extra unescaped quote inside value; outer delimiter mismatch (single vs double); quote structure invalid per YAML/Paradox grammar. | Exact source/target strings; quote position analysis; parser validation if available. | `CRITICAL` |
| `POTENTIAL_DEFECT` | Escaped quote count differs but structure appears valid; quote convention ambiguous (e.g., nested quotes with unclear escaping); literal backslash vs escape marker uncertainty. | Escape sequence analysis; grammar evidence reference. | `HIGH` |
| `VALID_DIFFERENCE` | Target uses different but valid quoting style allowed by target parser (if documented); escaped quotes preserved exactly in translated text. | Parser conformance evidence; reviewer rationale. | `LOW` |
| `INSUFFICIENT_EVIDENCE` | Quote structure valid in source but target parser behavior unknown; unconventional escaping not covered by grammar evidence; runtime string interpolation effects. | Grammar evidence `Unverified` reference; runtime test gap. | `MEDIUM` |

**Special Cases:**
- `\"` inside value is an escaped quote, not a delimiter.
- Literal `\n` is two characters (backslash + n), not a newline.
- YAML allows single-quoted strings but source uses double quotes exclusively.

---

### 4.3 Dollar Placeholders (`DOLLAR_PLACEHOLDER`)

**Invariant:** Preserve placeholder identifiers and modifiers inside `$...$`; ordering may change where semantics permit.

**Pattern:** `\$[^$\n]+\$` (complete placeholder including modifiers like `$NAME|Y$`)

| Outcome | Criteria | Evidence Required | Default Severity |
|---|---|---|---|
| `CONFIRMED_DEFECT` | Placeholder identifier changed (e.g., `$NAME$` → `$TITLE$`); modifier changed (`|Y` removed/added); placeholder deleted; extra placeholder inserted. | Exact placeholder extraction from both strings; identifier/modifier comparison. | `CRITICAL` if required substitution broken; `HIGH` otherwise |
| `POTENTIAL_DEFECT` | Placeholder moved within string; multiple placeholders reordered; adjacent text changed around placeholder. | Position mapping; semantic context analysis. | `HIGH` |
| `VALID_DIFFERENCE` | Placeholder moved for Vietnamese grammar; all identifiers and modifiers preserved exactly; semantic association verified. | Reviewer rationale; position mapping showing preservation. | `LOW` |
| `INSUFFICIENT_EVIDENCE` | Complex modifier syntax not fully documented (e.g., `$VAR|modifier1|modifier2$`); runtime substitution behavior unknown; placeholder in unsupported context. | Grammar evidence reference; runtime test gap. | `MEDIUM` |

**Special Cases:**
- Modifiers (e.g., `|Y`, `|R`, `|G`) are part of the identifier and must be preserved.
- Placeholder adjacency: `$A$$B$` vs `$A$ $B$` — spacing may differ but identifiers must match.

---

### 4.4 Formatting Tags (`FORMAT_TAG`)

**Invariant:** Preserve tag syntax, boundaries and nesting; visible text inside a tag may be translated where supported.

**Pattern:** `#[A-Za-z][A-Za-z0-9_]*(?::[^\s#!]+)?|#!` (opening tag with optional parameter, generic close `#!`)

**Subtype — Formatting Directives (`FORMAT_DIRECTIVE`):**  
Control directives such as `#indent_newline:\d+` are a syntactic subtype of formatting tags. They share the same opening `#` delimiter and generic close `#!` mechanics but have a fixed parameterized form without translatable visible content. Classification rules for directives are included here as a sub-table; they are not a separate core category.

| Outcome | Criteria | Evidence Required | Default Severity |
|---|---|---|---|
| `CONFIRMED_DEFECT` | Unbalanced tags (open without close, close without open); tag name mutated; nesting violated (crossing boundaries); generic close `#!` missing or extra; parameter syntax broken. | Tag stack analysis; exact tag boundary comparison. | `CRITICAL` if syntax broken; `HIGH` if nesting violated |
| `POTENTIAL_DEFECT` | Tag parameter changed; visible text inside tag modified but syntax preserved; tag order changed; nested tag structure altered. | Parameter comparison; visible text diff; nesting structure comparison. | `HIGH` |
| `VALID_DIFFERENCE` | Visible text inside tag translated (e.g., `#bold Important Text#!` → `#bold Văn bản quan trọng#!`); tag syntax and nesting preserved exactly. | Tag structure verification; reviewer rationale for visible text translation. | `LOW` |
| `INSUFFICIENT_EVIDENCE` | Game-supported tag set unknown; parameter semantics undocumented; runtime rendering behavior for nested tags unverified; custom tag extensions possible. | Grammar evidence `Unverified` reference; runtime test gap. | `MEDIUM` |

**Special Cases:**
- Generic close `#!` has no tag identity — LIFO stack validation required.
- Control directives (e.g., `#indent_newline:2`) are a subtype of `FORMAT_TAG` with fixed parameterized syntax and no translatable content; see sub-table below.
- Tag names are case-sensitive.

---

#### 4.4.1 Subtype: Formatting Directives (`FORMAT_DIRECTIVE`)

**Invariant:** Preserve directive syntax and parameters exactly.

**Pattern:** `#indent_newline:\d+`

| Outcome | Criteria | Evidence Required | Default Severity |
|---|---|---|---|
| `CONFIRMED_DEFECT` | Directive parameter changed (e.g., `#indent_newline:2` → `#indent_newline:3`); directive deleted; malformed directive syntax. | Exact directive extraction; parameter comparison. | `HIGH` |
| `POTENTIAL_DEFECT` | Directive moved; extra whitespace around directive; directive split across lines. | Position analysis; syntax validation. | `MEDIUM` |
| `VALID_DIFFERENCE` | Directive preserved exactly; position change with no semantic impact (if verified). | Reviewer rationale. | `LOW` |
| `INSUFFICIENT_EVIDENCE` | Directive behavior in target parser unverified; undocumented directive variants. | Grammar evidence reference. | `MEDIUM` |

**Special Cases:**
- Directives have no translatable visible content; only parameter values matter.
- Directive position may affect layout but not semantic token association.

---

### 4.6 Newlines (`NEWLINE`)

**Invariant:** Preserve intentional newline structure unless a documented, validated layout rule permits a difference.

**Evidence:** Literal `\n` (11,452 occurrences) and physical newlines in YAML.

| Outcome | Criteria | Evidence Required | Default Severity |
|---|---|---|---|
| `CONFIRMED_DEFECT` | Newline count mismatch (added/removed `\n` sequences); physical line break introduced where source has `\n`; UI structure broken (e.g., tooltip split incorrectly). | Exact newline position and count comparison; UI context analysis. | `HIGH` if UI structure affected; `MEDIUM` otherwise |
| `POTENTIAL_DEFECT` | Newline position changed but count preserved; `\n` vs physical newline difference; escaped vs literal newline ambiguity. | Position mapping; escape sequence analysis. | `MEDIUM` |
| `VALID_DIFFERENCE` | Documented layout rule permits difference (e.g., Vietnamese text requires different line breaks in UI); newline preserved but wrapped differently by UI engine. | Layout rule reference; reviewer rationale; UI test evidence. | `LOW` |
| `INSUFFICIENT_EVIDENCE` | UI rendering behavior for newlines unverified; runtime word-wrapping effects unknown; source newline intent ambiguous. | Runtime test gap; grammar evidence reference. | `MEDIUM` |

**Special Cases:**
- `\n` (two chars: backslash + n) vs actual newline in YAML — both represent newline but must be compared exactly.
- Physical multi-line strings not observed in source.

---

### 4.7 Icons (`ICON`)

**Invariant:** Preserve icon tokens such as `@gold!` exactly.

**Pattern:** `@[A-Za-z0-9_.-]+!`

| Outcome | Criteria | Evidence Required | Default Severity |
|---|---|---|---|
| `CONFIRMED_DEFECT` | Icon identifier changed (e.g., `@gold!` → `@silver!`); icon deleted; extra icon inserted; delimiter `!` missing or extra. | Exact icon token extraction; identifier comparison. | `HIGH` if gameplay info affected; `MEDIUM` otherwise |
| `POTENTIAL_DEFECT` | Icon moved within string; surrounding text changed; icon adjacency to other tokens altered. | Position mapping; context analysis. | `MEDIUM` |
| `VALID_DIFFERENCE` | Icon preserved exactly; position change for Vietnamese grammar with verified semantic equivalence. | Reviewer rationale; position mapping. | `LOW` |
| `INSUFFICIENT_EVIDENCE` | Icon rendering behavior unverified; undocumented icon tokens; runtime icon substitution possible. | Runtime test gap; game asset reference. | `MEDIUM` |

**Special Cases:**
- Icon tokens are gameplay-critical — changes affect displayed information.
- Do not replace icons with textual approximations during technical correction.

---

### 4.8 Escaped Quotes (`ESCAPED_QUOTE`)

**Invariant:** Preserve escape sequences and string semantics.

**Evidence:** 542 escaped quote occurrences across 18 files (`EU5VH-GRAMMAR-EVIDENCE-001`).

| Outcome | Criteria | Evidence Required | Default Severity |
|---|---|---|---|
| `CONFIRMED_DEFECT` | Escape sequence removed (e.g., `\"` → `"`); extra escape added; escape marker corrupted (e.g., `\\"`); containing string becomes invalid. | Escape sequence analysis; string validity check. | `CRITICAL` if string invalid; `HIGH` otherwise |
| `POTENTIAL_DEFECT` | Escape count differs but string appears valid; backslash escaping ambiguity (literal `\` vs escape marker); nested escaping complexity. | Backslash count analysis; grammar evidence reference. | `HIGH` |
| `VALID_DIFFERENCE` | Escape sequences preserved exactly; translated text around escapes with no escape modification. | Exact escape preservation verification. | `LOW` |
| `INSUFFICIENT_EVIDENCE` | Quote escaping convention in target parser unverified; mixed escaping styles; runtime string interpolation effects on escapes. | Grammar evidence `Unverified`; runtime test gap. | `MEDIUM` |

**Special Cases:**
- Distinguish literal backslash `\\` from escape marker `\"`.
- Odd number of preceding backslashes determines escape status.

---

## 5. Classification Decision Matrix (Summary)

The seven core mismatch categories defined by the Commission. `FORMAT_DIRECTIVE` is a subtype of `FORMAT_TAG` (see §4.4.1).

| Category | CONFIRMED_DEFECT | POTENTIAL_DEFECT | VALID_DIFFERENCE | INSUFFICIENT_EVIDENCE |
|---|---|---|---|---|
| SCOPE_OR_VARIABLE | Token mutated/deleted/inserted | Token moved, order changed | Token moved for grammar, verified | Complex/unsupported scope |
| QUOTE_STRUCTURE | Invalid quote structure | Escape count diff, ambiguous | Valid alt quoting (documented) | Parser behavior unknown |
| DOLLAR_PLACEHOLDER | ID/modifier changed/deleted | Reordered, position changed | Moved for grammar, verified | Complex modifier syntax |
| FORMAT_TAG | Unbalanced, name mutated, nesting broken | Param changed, visible text modified | Visible text translated, syntax preserved | Tag set unknown |
| NEWLINE | Count mismatch, UI broken | Position changed, count same | Documented layout rule permits | UI rendering unknown |
| ICON | Identifier changed/deleted | Moved, context changed | Preserved, grammar-verified move | Rendering unknown |
| ESCAPED_QUOTE | Escape removed/corrupted, string invalid | Count diff, ambiguity | Preserved exactly | Target parser unknown |

---

## 6. Evidence Requirements

Every classification must include:

1. **Source Evidence Reference:** File path, localization key, line number (from `EU5_V1.4.10_SOURCE_MANIFEST.json`).
2. **Exact Strings:** Source value and Vietnamese value (from audit).
3. **Token Analysis:** Extracted tokens for the relevant category (scope, placeholder, tag, icon, etc.).
4. **Difference Summary:** Precise description of what differs.
5. **Classification Rationale:** Evidence-based justification for the assigned outcome.
6. **Severity & Confidence:** Independent assignments with justification.
7. **Reviewer:** Assigned reviewer identity.
8. **Timestamp:** Classification date.

---

## 7. Traceability to Corpus

The `test_cases_v0.2.json` corpus (49 fixtures, 11 categories) provides executable test cases for the classification logic. Classification rules must be consistent with corpus expectations:

| Corpus Expectation | Typical Classification Mapping |
|---|---|
| `PASS` | `VALID_DIFFERENCE` or `CONFIRMED_DEFECT` (negative fixtures) |
| `FAIL` | `CONFIRMED_DEFECT` |
| `DETECT` | `POTENTIAL_DEFECT` or `VALID_DIFFERENCE` |
| `REVIEW_REQUIRED` | `POTENTIAL_DEFECT` or `INSUFFICIENT_EVIDENCE` |

**Note:** Corpus fixtures are synthetic or source-derived test cases. Real-world findings from the Full Key Audit may require additional nuance.

---

## 8. Review Lifecycle Integration (from `EU5VH-TECH-001 v0.1`)

```
DETECTED → CLASSIFIED → PENDING_REVIEW → APPROVED / REJECTED → COMMISSIONED → IMPLEMENTED → VALIDATED
```

- **CLASSIFIED:** Category, preliminary severity, confidence, and classification outcome assigned per this spec.
- **PENDING_REVIEW:** Evidence package ready for human assessment.
- **APPROVED:** Proposed resolution (correction, acceptance, deferral) accepted.
- **REJECTED:** Finding is not a defect or proposed resolution rejected; rationale mandatory.
- No transition from DETECTED or PENDING_REVIEW directly to IMPLEMENTED.

---

## 9. Compatibility and Dependencies

| Dependency | Version | Relationship |
|---|---|---|
| `EU5VH-TECH-001` (Review Spec) | `0.1` APPROVED | Governing specification; this spec extends with classification rules. |
| `EU5VH-GRAMMAR-EVIDENCE-001` | DRAFT | Source evidence for quote, escape, newline, token patterns. |
| `EU5VH-TECH-CORPUS-001` | `0.2` PROPOSED | Test fixtures validating classification logic. |
| `EU5_V1.4.10_SOURCE_MANIFEST.json` | Approved | Source file/key traceability. |
| `INDEPENDENT_AUDIT_FINDINGS_AND_CORRECTION_SPEC_v0.1.md` | Draft | Audit methodology and candidate counts reference. |

**Note on Taxonomy:** The Commission defines seven core mismatch categories. `FORMAT_DIRECTIVE` is treated as a syntactic subtype of `FORMAT_TAG` (see §4.4.1) and is not an eighth core category. Classification rules for directives are included as a sub-table under `FORMAT_TAG`. Corpus v0.2 includes one `FORMAT_DIRECTIVE` fixture for test coverage; this does not elevate it to core category status.

---

## 10. Limitations

1. **Audit Data Not Available:** The Full Key Audit individual findings (3,195+ records) are not in this repository. Classification rules are defined, but population of `CRITICAL_REVIEW_QUEUE.csv` requires that data.
2. **Parser Conformance Unverified:** Grammar evidence marks parser behavior as `Unverified` for many constructs. Classification defaults to conservative severity when evidence is insufficient.
3. **Corpus v0.2 is PROPOSED:** Not yet approved. Classification rules reference it for test alignment but do not depend on its approval.
4. **No Automated Classifier:** This spec defines human decision criteria. Automation would require separate implementation (out of scope).
5. **Vietnamese Localization Baseline:** Referenced as v1.2.4 in `EU5VH-TECH-001` but not independently verified in this commission.

---

## 11. Change Control

- This specification is **DRAFT** pending Project Owner review.
- Changes must be versioned and documented with rationale.
- Classification outcomes for existing findings must not be silently changed; version the change and document rationale (per corpus rule 7).
- Severity/confidence independence must be preserved in any revision.
