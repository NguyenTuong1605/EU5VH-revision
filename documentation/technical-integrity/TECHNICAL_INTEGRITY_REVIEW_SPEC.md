# EU5VH — TECHNICAL INTEGRITY REVIEW SPECIFICATION

- Document ID: `EU5VH-TECH-001`
- Version: `0.1`
- Status: **APPROVED**
- Workstream: A — Technical Integrity
- Reference baseline: EU5 v1.4.10 English source and Vietnamese localization baseline v1.2.4, as described in the Full Key Audit report dated 2026-12-31.
- Approval: approved by the project owner on 2026-12-31.

**Provenance Note:** This document was originally approved on branch docs/technical-integrity-foundation-v0.1 at commit 8546775 (based on incorrect baseline 14427c). For Commission EU5VH-COMMISSION-TI-001, it has been rebased to the approved baseline 57160176220041748b8f854d7fb1865f92b843ef (Merge PR #3: Technical Integrity Corpus v0.2). Content is unchanged; only baseline provenance is corrected.

## 1. Purpose

Define a repeatable technical review standard for comparing English source localization strings with Vietnamese strings. The standard must:

1. Detect structural differences that may affect parsing or in-game rendering.
2. Preserve dynamic game semantics such as scopes, variables, placeholders, formatting and icons.
3. Distinguish a detected difference from a confirmed defect.
4. Establish review, remediation and validation gates before any automated or manual bulk correction.

This specification governs technical integrity only. It does not approve terminology, translation quality, historical style or gameplay interpretation.

## 2. Foundational principles

1. The English localization file from the exact target game version is the technical reference, not an unquestionable template for Vietnamese word order.
2. A detected difference is initially **DETECTED**, not automatically an error.
3. Never silently alter, remove, synthesize or rename keys, scopes, variables, placeholders, formatting tags or icon tokens.
4. Reordering a dynamic token may be legitimate when required by Vietnamese grammar, provided the token and its semantic association remain intact.
5. Parser validity and semantic equivalence are separate checks.
6. Unsupported syntax or uncertain cases must be reported as `REVIEW_REQUIRED`; they must not be silently passed or auto-fixed.
7. Severity and detection confidence are independent dimensions.

## 3. Review scope and mismatch taxonomy

The audit report supplied to the project lists the following candidate mismatch counts. These counts are a baseline for triage, not a declaration that every record is defective.

| Category | Reported candidates | Required invariant | Default severity |
|---|---:|---|---|
| `SCOPE_OR_VARIABLE` | 3,195 | Preserve every bracketed scope/variable token exactly; movement is permitted, mutation is not. | HIGH; CRITICAL when parser structure or required semantics are broken |
| `QUOTE_STRUCTURE` | 1,422 | Preserve valid string boundaries and quote structure; escaped quotes must remain correctly escaped. | CRITICAL |
| `DOLLAR_PLACEHOLDER` | 830 | Preserve placeholder identifiers and modifiers inside `$...$`; ordering may change where semantics permit. | HIGH; CRITICAL when parsing or required substitution is broken |
| `FORMAT_TAG` | 609 | Preserve tag syntax, boundaries and nesting; visible text inside a tag may be translated where supported. | HIGH; CRITICAL when syntax is broken |
| `NEWLINE` | 188 | Preserve intentional newline structure unless a documented, validated layout rule permits a difference. | MEDIUM; HIGH when UI structure or meaning is affected |
| `ICON` | 53 | Preserve icon tokens such as `@gold!` exactly. | MEDIUM; HIGH when gameplay information is affected |
| `ESCAPED_QUOTE` | 3 | Preserve escape sequences and string semantics. | HIGH; CRITICAL when the containing string becomes invalid |

### 3.1 Scope and variable tokens

- Compare complete token identity, including case, punctuation, dots, underscores and quoted arguments.
- Do not compare only token counts: duplicate, missing, altered or substituted tokens must be detectable.
- Token order may differ only when the surrounding string's semantics remain equivalent.
- A moved token is not automatically valid; the reviewer must verify the relationship between token and translated phrase.

### 3.2 Quote structure

- Validate the complete localization value, not merely the first and last character.
- Distinguish outer string delimiters from escaped quotes inside the value.
- Any uncertain quote convention must be checked against the actual EU5 parser grammar.

### 3.3 Dollar placeholders

- Preserve the complete placeholder identifier and any modifiers exactly.
- A positional change is a reviewable translation operation, not an automatic defect.
- The checker must not infer that two different identifiers are equivalent because their surrounding text looks similar.

### 3.4 Formatting tags

- Preserve opening and closing syntax, tag names, parameters and nesting.
- Translate only user-visible text within the tag when the game syntax allows it.
- Treat malformed or unbalanced tags as high-risk pending parser confirmation.

### 3.5 Newlines

- Compare both escaped newline sequences and actual line boundaries where relevant.
- Report the exact position and count of differences.
- Do not normalize whitespace or newline sequences before preserving the original evidence.

### 3.6 Icons

- Preserve icon identifiers and delimiters exactly.
- Do not replace an icon with a textual approximation during technical correction.
- A changed icon may be intentional only with explicit evidence and review.

### 3.7 Escaped quotes

- Preserve the backslash and quote as a single escape sequence where required by the source format.
- Distinguish a literal backslash from an escape marker.
- Validate the entire containing string after any change.

## 4. Severity model

| Severity | Meaning | Required handling |
|---|---|---|
| CRITICAL | Confirmed or strongly indicated risk of parser failure, crash, invalid string structure or loss of essential runtime substitution. | Block release; resolve and validate before proceeding. |
| HIGH | Dynamic behavior, displayed information or gameplay meaning may be incorrect. | Mandatory human review before release. |
| MEDIUM | Layout, readability or non-critical display behavior may be affected. | Classify and resolve or explicitly defer. |
| LOW | Difference has been verified as harmless under the target version and context. | Record rationale; no correction required. |

Severity must not be used as a proxy for confidence. Store both independently.

## 5. Review lifecycle

`DETECTED → CLASSIFIED → PENDING_REVIEW → APPROVED / REJECTED → COMMISSIONED → IMPLEMENTED → VALIDATED`

- **DETECTED**: a tool reports a difference.
- **CLASSIFIED**: category, preliminary severity and confidence are assigned.
- **PENDING_REVIEW**: evidence is ready for human assessment.
- **APPROVED**: a proposed resolution is accepted.
- **REJECTED**: the finding is not a defect or the proposed resolution is rejected; rationale is mandatory.
- **COMMISSIONED**: an explicit work order authorizes a bounded correction.
- **IMPLEMENTED**: the authorized change has been made.
- **VALIDATED**: the corrected result passes the applicable checks.

No transition from DETECTED or PENDING_REVIEW directly to IMPLEMENTED is permitted.

## 6. Review record

Each finding should record at least:

- `issue_id`
- `file_path`
- `localization_key`
- `source_version`
- `issue_type`
- `severity`
- `confidence`
- `source_value`
- `vietnamese_value`
- `expected_signature`
- `actual_signature`
- `detected_difference`
- `classification`
- `review_status`
- `reviewer`
- `resolution`
- `validation_result`

Original source and target values must remain available as evidence after a correction.

## 7. Automation requirements

The validator should support:

1. UTF-8 input and explicit BOM handling.
2. Parser-aware extraction of localization keys and quoted values.
3. Duplicate-key detection.
4. Quote and escape validation.
5. Exact token extraction for bracketed scopes and variables.
6. Dollar-placeholder extraction, including modifiers.
7. Formatting-tag structure and nesting checks.
8. Escaped and literal newline checks.
9. Icon-token checks.
10. Deterministic, machine-readable findings with source locations.
11. A `REVIEW_REQUIRED` outcome for unsupported or ambiguous syntax.
12. Reproducible output with tool version, game version, input hashes and run timestamp.

Regular expressions may be used for preliminary detection, but must not be treated as a complete parser for the game's localization grammar.

## 8. Acceptance criteria

A technical validation run is acceptable only when:

- No confirmed parser errors remain in the release scope.
- No unresolved CRITICAL findings remain.
- All HIGH findings have a recorded human decision.
- MEDIUM and LOW findings are resolved or explicitly dispositioned.
- Every automated result is reproducible from recorded inputs and tool version.
- The review corpus passes with the expected outcomes.
- No out-of-scope localization files or keys were modified.

Zero raw differences is not itself an acceptance criterion: legitimate Vietnamese token movement and other verified differences must be handled by rules and review.

## 9. Scope restrictions

This specification does not authorize:

- Bulk correction of the reported 6,300 technical mismatch records.
- Synchronization of the reported 27,651 missing keys.
- Deletion of the reported 2,468 extra keys or the Grand Embassy Vietnamese-only file.
- Translation or glossary changes.
- Modification of localization files on `main`.
- Automated rewriting of tokens without a separate approved and commissioned change.

Any such work requires a separate scope, review and authorization.

## 10. Known limitations and validation gates

- The exact EU5 localization parser grammar has not yet been independently formalized in this document.
- The severity model is a project control model; its runtime consequences must be validated against the target game version.
- Signature normalization must distinguish legitimate token movement from token mutation, loss, duplication or semantic reassociation.
- The accompanying Technical Integrity Test Corpus is a synthetic baseline. Its cases validate checker behavior and review policy; they do not, by themselves, prove compatibility with every EU5 parser construct.
- Before using the validator for bulk review, compare the corpus against the actual game parser and expand it with real source examples from the target version.

## 11. Version history

| Version | Status | Change |
|---|---|---|
| 0.1 | APPROVED | Initial technical integrity review specification approved by the project owner on 2026-12-31. |

**Provenance Note:** This document was originally approved on branch docs/technical-integrity-foundation-v0.1 at commit 8546775 (based on incorrect baseline 14427c). For Commission EU5VH-COMMISSION-TI-001, it has been rebased to the approved baseline 57160176220041748b8f854d7fb1865f92b843ef (Merge PR #3: Technical Integrity Corpus v0.2). Content is unchanged; only baseline provenance is corrected.