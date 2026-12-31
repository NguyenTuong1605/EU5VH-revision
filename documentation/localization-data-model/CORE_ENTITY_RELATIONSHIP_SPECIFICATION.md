# Core Entity and Relationship Specification

- **Document ID:** EU5VH-LDM-002
- **Version:** 0.1
- **Status:** DRAFT
- **Owner:** Project Owner
- **Depends on:** EU5VH-LDM-001 v0.1 (DRAFT)
- **Related proposal:** EU5VH-DATA-001 v0.4 (DRAFT; PR #5)
- **Last updated:** 2026-12-31

> This is a logical entity specification, not a physical schema. Field names are conceptual identifiers and do not prescribe JSON properties, SQL columns, or implementation types.

## 1. Purpose

Define the responsibilities, identity boundaries, and relationships of the core records in the EU5 localization data model.

The detailed conceptual model in EU5VH-DATA-001 v0.4 remains a related DRAFT proposal. This document establishes a modular Foundation view and preserves the accepted source-revision policy without authorizing implementation.

## 2. Entity catalogue

### 2.1 Source and technical structure

| Entity | Responsibility | Identity / boundary |
|---|---|---|
| `GameBuild` | Identifies an upstream game build/source snapshot context | Build identifier plus source provenance; version label alone may be insufficient |
| `FileSnapshot` | Captures one exact file artifact at a path/build | Immutable file content and file-level metadata |
| `LocalizationEntry` | Represents a logical localization item | Stable internal identity; key is an attribute/candidate coordinate, not automatically the permanent ID |
| `EntryOccurrence` | Represents one physical declaration | One occurrence in one FileSnapshot; duplicates are retained |
| `SourceStringRevision` | Represents one exact source-string lexical revision | New identity for every distinct exact `raw_lexeme` |
| `SourceObservation` | Links a source revision to an occurrence where it was observed | One revision + one occurrence; build provenance is derived through the occurrence and FileSnapshot |
| `TechnicalTokenOccurrence` | Records one derived technical construct in a string revision | Ordered occurrence with raw token, type, context, nesting and declared span coordinates |
| `StructuralSignature` | Records a versioned derived structural representation | Bound to one exact string revision and named parser/schema version |

### 2.2 Linguistic and translation data

| Entity | Responsibility | Identity / boundary |
|---|---|---|
| `Locale` | Identifies a language/locale in the project | Locale identity is not inferred solely from a filename suffix |
| `Concept` | Represents an underlying game or historical meaning | Meaning identity, independent of language surface form |
| `Term` | Represents a locale-specific expression of a concept | One concept + locale + usage/status context |
| `TermBinding` | Connects a translation revision/span to a concept and term | Explicit, reviewable binding; automated suggestions are not confirmed bindings |
| `TranslationRevision` | Represents one translation attempt/revision | Exact source revision + target locale + immutable translation content |
| `TranslationMemoryEntry` | Reusable reference to an originating translation revision | Provenance-linked aid; not an independent authority or approval |

### 2.3 Governance and quality

| Entity | Responsibility | Identity / boundary |
|---|---|---|
| `EvidenceRecord` | Stores provenance supporting a claim, observation or decision | Evidence is reusable by multiple subjects; each relationship is explicit |
| `ReviewDecision` | Records a human decision on an exact artifact revision | Decision applies to the referenced revision, not automatically to later revisions |
| `QARun` | Records one execution of a named quality profile/tool | Reproducible run context, including versions and inputs |
| `QAResult` | Records one finding/result from a QARun | Bound to the exact rule and artifact revision assessed |
| `ExportPolicy` | Defines versioned export eligibility rules | Policy version and approval state are explicit |
| `ExportManifest` | Records a specific generated/validated/released output set | Exact inputs, policy, tools, hashes, exceptions and validation evidence |

## 3. Identity rules

### 3.1 Logical identity versus source coordinates

A raw key is not sufficient as a universal permanent identifier. Keys may be reused, renamed, moved, scoped by a loader namespace, or collide in future source/target datasets.

The model therefore separates:
- stable internal identity (`LocalizationEntry`);
- source coordinates (key, file path, build, occurrence index);
- exact source content identity (`SourceStringRevision`);
- physical declaration identity (`EntryOccurrence`).

No global key uniqueness constraint is specified by this Foundation.

### 3.2 Occurrence-first duplicate handling

Every declaration is represented as a distinct `EntryOccurrence`, including repeated declarations with identical keys or values.

Do not apply first-wins, last-wins, file-order, or other effective-value resolution without direct runtime evidence. The current v1.4.10 source survey's lack of duplicate keys is limited to that inspected snapshot and is not a loader-behavior guarantee.

### 3.3 Source revision identity

The exact lexical representation and decoded value are different concepts:

- `raw_lexeme`: exact source lexeme, including the value's outer delimiters and escape characters, retained losslessly.
- `parsed_value`: decoded payload, available only under a named parser/decoding policy whose behavior is known.
- `lexical_hash`: hash of exact raw lexical bytes.
- `parsed_value_hash`: hash of parsed content when available.

**Accepted rule:** every change to exact `raw_lexeme` MUST create a new `SourceStringRevision`, even if `parsed_value` is unchanged. Parsed equivalence is a separate derived relationship, tied to a named parser/decoding-policy version and evidence. It does not merge revisions or automatically carry translation approval or technical QA forward.

This rule is an accepted Project Owner architecture decision recorded in PR #5; PR #5 itself remains DRAFT.

### 3.4 Translation identity

A `TranslationRevision` must reference:
- one `LocalizationEntry`;
- one exact `SourceStringRevision` belonging to that entry;
- one target `Locale`;
- its own immutable translated content and lifecycle history.

A changed source revision does not silently rebind an existing translation. The translation becomes a candidate for stale-source assessment.

## 4. Relationship model

```text
GameBuild 1 ── * FileSnapshot
FileSnapshot 1 ── * EntryOccurrence
LocalizationEntry 1 ── * EntryOccurrence
LocalizationEntry 1 ── * SourceStringRevision
SourceStringRevision 1 ── * SourceObservation
EntryOccurrence 1 ── * SourceObservation

SourceStringRevision 1 ── * TranslationRevision
Locale 1 ── * TranslationRevision

SourceStringRevision / TranslationRevision
  1 ── * TechnicalTokenOccurrence
  1 ── * StructuralSignature

Concept 1 ── * Term
TranslationRevision 1 ── * TermBinding
Term 1 ── * TermBinding

EvidenceRecord * ── * supported subjects (explicit links)
ReviewDecision * ── 1 exact reviewed revision
QARun 1 ── * QAResult
ExportPolicy 1 ── * ExportManifest
ExportManifest ── exact TranslationRevision / validation / output evidence
```

This diagram expresses conceptual cardinalities. It does not mandate a relational database or a specific join-table design.

## 5. Relationship constraints

1. An `EntryOccurrence` belongs to one `LocalizationEntry` and one `FileSnapshot`.
2. A `SourceObservation` references one `SourceStringRevision` and one `EntryOccurrence`; their logical entry identities must agree.
3. Build provenance for an observation is derived through `EntryOccurrence → FileSnapshot → GameBuild`; do not maintain a second independently writable build identity on the observation.
4. A `TranslationRevision` references one exact source revision and one target locale; the entry identity must agree with the source revision.
5. A token occurrence references exactly one source or translation revision.
6. A `ReviewDecision` applies to an exact immutable artifact revision.
7. A `QAResult` identifies the exact revision, rule, and run that produced it.
8. Evidence may support multiple subjects, but every support relationship must be explicit.
9. A `ExportManifest` references exact translation revisions, an approved policy version, validation evidence, and output hashes.
10. Superseded, rejected, or deprecated records remain historically queryable.

## 6. Translation Memory boundary

A Translation Memory entry is a reference to an originating `TranslationRevision` with provenance and reuse context. It may support retrieval and suggestions, but it:
- does not become an independent translation authority;
- does not confer Approved status;
- does not bypass source-revision matching;
- does not override terminology or technical-integrity rules;
- must preserve the originating locale, source binding, review status, and evidence context.

Translation Memory implementation and population are outside this Foundation commission.

## 7. Naming and compatibility with the v0.4 proposal

The v0.4 proposal uses the entity names `LocalizationEntry`, `FileSnapshot`, `TranslationRevision`, `ReviewDecision`, `QARun`, and `QAResult`. Those names are retained here to avoid introducing competing aliases.

Earlier conceptual discussion used broader labels such as “LocalizationUnit”, “SourceFileArtifact”, “TranslationUnit”, “ReviewRecord”, and “ValidationRun”. For this Foundation, treat those as descriptive concepts only, not additional entity types. Any future rename requires an explicit model revision and migration/compatibility analysis.

## 8. Open decisions

- Whether `LocalizationEntry` identity is global to the project or scoped by a verified namespace.
- How candidate key renames and file relocations are represented and evidenced.
- Whether whole-string translation revisions are sufficient or segment-level entities are required.
- Which parser and decoding policy can produce reliable parsed values and source spans.
- Whether Translation Memory needs a separate normalized record or can initially be a derived index over translation revisions.
- Which evidence relationships require formal claim records in addition to EvidenceRecord links.

## 9. Acceptance criteria

- [ ] Every entity has a distinct responsibility and identity boundary.
- [ ] Logical identity is separate from key/path/build/occurrence coordinates.
- [ ] Duplicate declarations remain individually represented.
- [ ] Source revision identity follows the exact raw-lexeme rule.
- [ ] Translation revisions bind to exact source revisions and locales.
- [ ] Evidence, review, QA, and export records preserve exact revision provenance.
- [ ] Translation Memory is explicitly non-authoritative.
- [ ] No physical schema or implementation detail is mandated.

## 10. Change history

| Version | Date | Status | Change |
|---|---|---|---|
| 0.1 | 2026-12-31 | DRAFT | Initial core entity and relationship specification. |
