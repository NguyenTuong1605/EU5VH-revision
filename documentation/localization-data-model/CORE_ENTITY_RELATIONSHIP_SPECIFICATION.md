# Core Entity and Relationship Specification

- **Document ID:** EU5VH-LDM-002
- **Version:** 0.1
- **Status:** APPROVED
- **Owner:** Project Owner
- **Depends on:** EU5VH-LDM-001 v0.1 (APPROVED)
- **Related proposal:** EU5VH-DATA-001 v0.4 (DRAFT; PR #5)
- **Last updated:** 2026-12-31

> This is a logical entity specification, not a physical schema. Field names are conceptual identifiers and do not prescribe JSON properties, SQL columns, or implementation types.

## 1. Purpose

Define the responsibilities, identity boundaries, and relationships of the core records in the EU5 localization data model.

The detailed conceptual model in EU5VH-DATA-001 v0.4 remains a related DRAFT proposal. This document establishes a modular Foundation view and preserves the accepted source-revision policy without authorizing implementation.

## 2. Entity catalogue

### 2.0 Project and Dataset context

`Project` and `Dataset` are contextual logical concepts inherited from EU5VH-DATA-001 v0.4, not implementation entities introduced by this Foundation. They provide the following necessary boundaries:

- `Project` owns the project-level identity context, source locale, target locales, game builds, governance policy, and release context.
- `Dataset` is a logical collection of snapshots and derived records. It may be used to scope an import, snapshot set, review, QA result, or export. Exact entity fields and cardinalities are unresolved.

Until a later specification defines them, no required cardinality is invented. `LocalizationEntry` identity must include the Project context. Dataset membership is collection/provenance scope by default and is not an identity component; it may become part of identity only through an explicit, approved identity policy supported by namespace and collision evidence. A key is not globally unique. `GameBuild`, `FileSnapshot`, `Locale`, `Dataset`, and `Project` must remain distinguishable.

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
| `EvidenceRecord` | Stores provenance supporting a claim, observation or decision | Evidence is reusable by multiple subjects through explicit typed EvidenceLinks |
| `ReviewDecision` | Records a human decision on an exact artifact revision or policy version | Subject type, exact subject/revision, authority, scope, rationale, evidence and timestamp are explicit |
| `QARun` | Records one execution of a named quality profile/tool | Reproducible run context identifies exact subject scope, inputs, rule/profile, tool, time and outcome |
| `QAResult` | Records one finding/result from a QARun | Bound to the exact subject/revision, rule, severity, evidence and disposition; it does not extend scope |
| `ExportPolicy` | Defines versioned export eligibility rules | Policy version and approval state are explicit |
| `ExportManifest` | Records a specific output artifact and manifest lifecycle | Exact inputs, policy, tools, hashes, exceptions, validation evidence and lifecycle; release is separately authorized |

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

EvidenceRecord 1 ── * EvidenceLink
EvidenceLink * ── 1 exact Subject / revision / policy
EvidenceLink * ── 1 exact Claim / observation / finding / decision
ReviewDecision * ── 1 exact reviewed revision
QARun 1 ── * QAResult
ExportPolicy 1 ── * ExportManifest
ExportManifest ── exact TranslationRevision / validation / output evidence
```

This diagram expresses conceptual cardinalities. It does not mandate a relational database or a specific join-table design.

### 4.1 EvidenceLink

The evidence relationship is a logical typed link, not a physical join-table requirement and not a second evidence entity. Each `EvidenceLink` identifies exactly one `EvidenceRecord`, one exact subject, and one claim, observation, finding, or decision. A subject or evidence record may participate in multiple links; a single link must not ambiguously bundle multiple subjects or claims.

An `EvidenceLink` must identify at least:

- the exact `EvidenceRecord`;
- exactly one subject type and exact subject identity;
- the exact subject identity and, where applicable, immutable revision or policy version;
- the claim, observation, finding, or decision supported;
- the relationship scope and boundaries;
- provenance and locator information inherited from or associated with the evidence;
- relationship polarity: Supporting, Contradicting, or Qualifying, where applicable;
- evidence status and limitations that qualify the relationship.

The subject may be a `SourceObservation`, `SourceStringRevision`, `TranslationRevision`, `ReviewDecision`, `QAResult`, `FileSnapshot`, `Dataset`, or `ExportManifest`, among other canonically defined subjects. The link must connect a decision or finding to the evidence that can explain it. An evidence link cannot make `EvidenceRecord` a universal approval token.

## 5. Relationship constraints

1. An `EntryOccurrence` belongs to one `LocalizationEntry` and one `FileSnapshot`.
2. A `SourceObservation` references one `SourceStringRevision` and one `EntryOccurrence`; their logical entry identities must agree.
3. Build provenance for an observation is derived through `EntryOccurrence → FileSnapshot → GameBuild`; do not maintain a second independently writable build identity on the observation.
4. A `TranslationRevision` references one exact source revision and one target locale; the entry identity must agree with the source revision.
5. A token occurrence references exactly one source or translation revision.
6. A `ReviewDecision` applies to an exact immutable artifact revision.
7. A `QARun` identifies exact input artifacts/revisions, assessment scope, rule/profile, tool version, and timestamps. A `QAResult` identifies the exact subject/revision, rule, run, severity, result, findings, evidence and disposition.
8. Evidence may support multiple subjects, but every support relationship must be explicit.
9. A `ExportManifest` references exact translation revisions, an approved policy version, validation evidence, and output hashes.
10. Superseded, rejected, or deprecated records remain historically queryable.

### 5.1 Evidence traceability

An evidence relationship is insufficient when it only says "the evidence supports the subject". It must record or resolve the subject identity/revision, scope, claim/finding/decision, and EvidenceRecord locator/provenance. A missing or ambiguous link means the decision or finding lacks traceability and must not be reported as evidence-complete.

Contradicting evidence does not erase supporting evidence. Qualifying evidence records the boundary or exception of a conclusion. Evidence status, relationship polarity, and decision status are independent fields.

### 5.2 String-revision ownership invariants

`TechnicalTokenOccurrence` and `StructuralSignature` are derived observations of exactly one owner:

- the owning revision is either a `SourceStringRevision` or a `TranslationRevision`;
- the revision type and exact revision identity are explicit and stable;
- the revision reference must resolve to an existing revision of the declared type;
- the owner is never both a source revision and a translation revision;
- parser/grammar/schema versions are recorded when they affect tokenization or structure;
- reprocessing under a new parser or signature-schema version creates a new derived record and preserves the prior record;
- raw source/text and historical observations are never overwritten to simulate reprocessing.

An owner may be Source or Translation, but the exact type and identity must remain unambiguous. If the revision cannot be resolved or ownership is ambiguous, the record is invalid rather than eligible for technical comparison.

### 5.3 Negative-test integrity rules

The following invalid conditions are prohibited by the relationship constraints:

| ID | Required prohibition |
|---|---|
| N01 | A `SourceObservation` must link a revision and occurrence with the same `LocalizationEntry`; otherwise it is invalid. |
| N02 | A `TranslationRevision` must bind to a source revision with the same entry identity. |
| N03 | Every derived token or signature must have exactly one resolvable owner revision. |
| N04 | A derived token/signature record must not link both owner types. |
| N05 | A structural signature must identify exact owner revision, parser/version, and signature schema/version. |
| N06 | A supported decision/finding must have an explicit EvidenceLink with exact subject and scope. |
| N07 | A passed technical result cannot create translation approval. |
| N08 | `Eligible` does not imply that an `ExportManifest` lifecycle state is `Released`. |
| N09 | Raw lexical source changes create distinct revisions; approval and QA are not inherited. |
| N10 | Unknown syntax remains preserved and is not silently validated or normalized. |
| N11 | Reprocessing creates append-oriented observations/signatures; it does not overwrite history. |
| N12 | A `ReviewDecision` binds to an exact immutable revision and does not apply to a later revision. |
| N13 | QA for a source revision does not prove translation or pair success. |
| N14 | A generic `Approved` decision is not approval for another subject type. |
| N15 | A manifest lifecycle `Validated` requires exact inputs and validation context. |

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

- Exact `Project` and `Dataset` logical entities and cardinalities, pending a later specification.
- Which `LocalizationEntry` scope fields are required when project, namespace, mod, or dataset boundaries differ.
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
- [ ] Project/Dataset context is explicit and unresolved cardinalities are not invented.
- [ ] Evidence relationships preserve subject, revision, scope, provenance, and polarity.
- [ ] Token and signature ownership has exactly one resolvable source or translation revision.
- [ ] Reprocessing is append-oriented and parser/schema provenance is retained.
- [ ] The N01–N15 invalid conditions are documented and preventable.

## 10. Change history

| Version | Date | Status | Change |
|---|---|---|---|
| 0.1 | 2026-12-31 | APPROVED | Project Owner approved Foundation v0.1. |
| 0.1 | 2026-12-31 | DRAFT | Initial core entity and relationship specification. |
| 0.1 | 2026-12-31 | DRAFT | Added Project/Dataset context, explicit EvidenceLink traceability, strict derived-revision ownership, N01–N15 relationship rules, and strengthened acceptance criteria. |
| 0.1 | 2026-12-31 | DRAFT | Final semantic correction: made EvidenceLink cardinality explicit and aligned Dataset membership with the Project-level identity rule. |
