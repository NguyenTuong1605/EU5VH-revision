# Localization Data Model

- Document ID: EU5VH-DATA-001
- Version: 0.4
- Status: DRAFT
- Owner: Project Owner
- Depends on: EU5VH-GOV-001 v0.1 (APPROVED); EU5VH-TECH-001 v0.1 (APPROVED)
- Evidence considered: EU5VH-GRAMMAR-EVIDENCE-001 (DRAFT); Technical Integrity Corpus v0.2 proposal (DRAFT)
- Last updated: 2026-12-31

> This is a conceptual and logical design proposal. It does not authorize database implementation, migration, parser/validator implementation, automated translation, export implementation, or modification of localization YAML files.

## 1. Purpose

Define a durable model for EU5 localization data across source game versions, target locales, translation revisions, terminology, technical tokens, evidence, quality checks, and controlled exports.

The model must preserve stable identity, exact source provenance, independent source and translation histories, duplicate occurrences, technical structure, terminology governance, reproducible validation, and export traceability.

## 2. Design principles

1. Identity is not content: a logical entry, file occurrence, source revision, and translation revision are distinct records.
2. Source snapshots and observations are immutable evidence. New observations or content create new records; prior evidence is not overwritten.
3. Every translation references an exact source revision and target locale.
4. Raw lexical representation and parsed value are distinct and must both be retained when available.
5. Technical constructs are represented with type, multiplicity, order, nesting/context, and provenance; a flat unordered token set is insufficient.
6. Observed source syntax, inferred grammar, and unverified runtime behavior must remain distinguishable.
7. Duplicate occurrences are preserved; effective game-loader resolution is not guessed.
8. Statuses are explicit and domain-specific. Draft is never implicitly Approved.
9. Evidence is attached to the claim, observation, or decision it supports.
10. Format adapters are replaceable; the internal model is not tied to YAML.
11. History is append-oriented. Superseded records remain auditable.
12. Automated checks provide evidence, not semantic approval.

## 3. Scope

Included: project/build/locale metadata; file snapshots; localization entry identity; entry occurrences; source revisions and source observations; translation revisions; technical token occurrences and structural signatures; terminology concepts and terms; evidence; review decisions; QA runs/results; versioned export policies and manifests.

Excluded from v0.2: physical database choice, schema migrations, runtime loading, translation memory algorithms, machine translation, automated YAML repair, editor UI, validator implementation, export implementation, release packaging.

## 4. Conceptual architecture

    Project
      ├── GameBuild
      ├── Locale
      └── Dataset
           ├── FileSnapshot
           │    └── EntryOccurrence ── LocalizationEntry
           │              │                  ├── SourceStringRevision
           │              └── SourceObservation ─┘
           │                                     └── TranslationRevision [per locale]
           ├── TechnicalTokenOccurrence / StructuralSignature
           ├── Terminology: Concept ── Term ── TermBinding
           ├── EvidenceRecord
           ├── ReviewDecision
           ├── QARun ── QAResult
           └── ExportPolicy ── ExportManifest

This is a conceptual diagram, not a physical schema. SourceObservation is the explicit association between a source revision and the build/file occurrence in which it was observed.

## 5. Core entities

### 5.1 Project

Fields: project_id, name, default_source_locale, created_at, status.

### 5.2 GameBuild

Fields: game_build_id, game_title, version_label, upstream_build_identifier, observed_at, source_manifest_id, notes.

A version label alone may not uniquely identify a source snapshot. Preserve an upstream build identifier or source manifest checksum where available.

### 5.3 Locale

Fields: locale_id, language_name, script, is_source_locale.

Do not assume locale code, file suffix, and display language name are interchangeable.

### 5.4 FileSnapshot

Represents one immutable file captured at one game build and path.

Fields: file_snapshot_id, game_build_id, relative_path, file_role, locale_id, encoding, bom_present, line_ending, raw_content_hash, parser_status, parser_version, imported_at.

The raw content hash is computed over the exact file bytes. Encoding/BOM and line-ending metadata describe the captured file; they must not be silently normalized before provenance is recorded.

A moved or renamed file creates a new FileSnapshot. File continuity is represented separately and requires evidence.

### 5.5 LocalizationEntry

Represents a logical localization identity, not a file occurrence or text value.

Fields: entry_id, project_id, canonical_key, namespace_hint, identity_scope, lifecycle_status, created_at.

**Provisional identity candidate:** project_id + canonical_key.

The EU5 v1.4.10 English-source survey reports 253,404 entries across 584 files and no repeated key names within a file or across the surveyed source tree. This is source-snapshot evidence, not proof of uniqueness in every locale, future build, mod, or loader namespace. Therefore:

- Keep namespace and path as provenance/classification, not as an automatically authoritative identity component.
- Do not create or enforce a unique project-plus-key constraint until source/target corpus evidence and namespace behavior are reviewed.
- If a key collision is later observed, preserve each occurrence and record the collision context; do not silently split or merge logical identities.
- Suspected key renames or relocations are candidate lineage relationships, not automatic identity equivalence.

### 5.6 EntryOccurrence

Connects a logical entry to one physical declaration in a file snapshot.

Fields: occurrence_id, entry_id, file_snapshot_id, source_span_start, source_span_end, source_span_unit, source_span_origin, occurrence_index, parser_record_id, raw_key_lexeme, occurrence_status.

**Source-span contract:** offsets are half-open `[start, end)` byte offsets into the exact raw file byte sequence, beginning at byte 0 and including any UTF-8 BOM. `source_span_unit` is therefore `BYTE`; `source_span_origin` is `RAW_FILE_START_INCLUSIVE_BOM`. A parser that cannot provide these offsets must leave the span unavailable rather than substitute decoded-character offsets. String-level token spans use their separately declared coordinate system and must not be compared directly with file-level byte offsets.

Every declaration is a separate occurrence, including repeated declarations of the same key. An occurrence is not discarded merely because another occurrence has the same key or value.

### 5.7 SourceStringRevision

Represents a distinct source-string content revision for one LocalizationEntry.

Fields: source_revision_id, entry_id, source_locale_id, raw_lexeme, parsed_value, lexical_hash, parsed_value_hash, supersedes_revision_id, created_at.

The fields have distinct meanings:
- `raw_lexeme` is the exact UTF-8 lexical byte sequence for the value token as it appears in the file, including its outer double-quote delimiters and any escape characters, but excluding the key, separator, indentation, and trailing line ending. It is retained losslessly; no escape decoding or Unicode normalization is applied.
- `parsed_value` is the decoded string payload produced by the named parser after removing the outer delimiters and applying only the parser's verified escape rules. If parsing is unsupported or uncertain, it is unavailable and the parse status records that limitation.
- `lexical_hash` hashes the exact bytes represented by `raw_lexeme`; `parsed_value_hash` hashes the UTF-8 encoding of `parsed_value` when available.

The ambiguous `raw_value` field is removed because it duplicated an undefined notion of raw content. A content revision is not tied to one physical occurrence or one build. The same entry content may be observed in multiple builds or file locations. Lexical changes that decode to the same parsed value remain distinguishable through `lexical_hash`.

 **Revision identity rule (accepted architecture decision):** every change to the exact `raw_lexeme` creates a new `SourceStringRevision`, even when `parsed_value` is unchanged. A source revision is therefore an immutable record of the exact lexical representation reviewed. A change to quoting, escaping, or other lexical representation must not be hidden by parsed-value equivalence.

Parsed equivalence is a separate, derived relationship between two or more SourceStringRevisions whose `parsed_value` is demonstrably identical under a named parser version and decoding policy. It must record the parser/decoding-policy version and evidence used to establish equivalence. It does not merge revision identities, supersede the need for exact source binding, or automatically transfer translation approval or technical QA results from one lexical revision to another.

### 5.8 SourceObservation

Records that a SourceStringRevision was observed at a particular occurrence and build.

Fields: source_observation_id, source_revision_id, occurrence_id, observed_at, parser_version, parse_status, evidence_id, notes.

The authoritative build provenance is derived through `occurrence_id → EntryOccurrence.file_snapshot_id → FileSnapshot.game_build_id`. Do not store a second `game_build_id` on SourceObservation in the logical model; duplicating it creates an avoidable consistency invariant. A future query-optimized physical view may expose the derived build identifier without making it an independently writable attribute.

This entity replaces first_seen_build_id / last_seen_build_id on SourceStringRevision. First/last fields lose the many-to-many observation history and cannot represent multiple paths, files, or builds without ambiguity.

### 5.9 TranslationRevision

Represents one proposed or accepted translation of one exact source revision for one target locale.

Fields: translation_revision_id, entry_id, source_revision_id, target_locale_id, translated_value, status, author_or_agent, created_at, supersedes_translation_revision_id, rationale, review_decision_id.

A translation must reference the exact source revision it addresses. If the source changes, the prior translation is not silently rebound; it becomes potentially stale and requires assessment. A source revision may have multiple translation revisions for the same locale during drafting and review.

### 5.10 TechnicalTokenOccurrence

Represents one protected technical construct in a source or translation revision.

Fields: token_occurrence_id, string_revision_type, string_revision_id, token_type, raw_token, ordinal, parent_token_occurrence_id, nesting_depth, span_start, span_end, span_unit, token_context, parse_confidence, evidence_id.

The initial model must distinguish at least:

- SCOPE_OR_VARIABLE — bracketed scope/function expressions, including nested calls and modifiers.
- DOLLAR_PLACEHOLDER — complete dollar-delimited placeholder including its modifier text.
- FORMAT_TAG — paired or closing formatting constructs such as #G ... #!.
- FORMAT_DIRECTIVE — control directives such as #indent_newline:2; do not model these as paired formatting tags.
- ICON — icon forms such as @gold!; dynamic or bracket-composed icon expressions may require a separate subtype or REVIEW_REQUIRED classification.
- NEWLINE_ESCAPE — literal backslash+n sequence(s), distinct from a physical line feed.
- ESCAPED_QUOTE — escaped internal double quote such as \".
- QUOTE_STRUCTURE — outer string delimiters and escaped-boundary information, if the parser exposes them.

Do not assume every bracketed expression is a scope: source evidence also shows bracket-composed icon forms such as [$ICON$_i]. Preserve raw text and parse confidence where classification is uncertain.

**Position contract:** every span must declare its unit and coordinate origin. Proposed logical representation:
- byte offsets relative to the exact raw file byte sequence, including any BOM, for file-level provenance;
- decoded Unicode code-point offsets relative to the decoded string payload, excluding the outer lexical delimiters, for string-level token spans.

These are two different coordinate systems and must never be compared as if interchangeable. The exact span convention is a v0.2 design proposal and must be confirmed against the chosen parser before implementation.

### 5.11 StructuralSignature

A derived, versioned representation for structural comparison.

Fields: signature_id, string_revision_type, string_revision_id, signature_schema_version, parser_version, token_sequence, token_multiset, formatting_tree, directive_sequence, newline_pattern, quote_structure, signature_hash.

A signature is derived evidence, not a replacement for raw text or token records. It must be reproducible using a named parser and schema version.

The representation must support:
- exact token identity and multiplicity;
- sequence/order comparison;
- permitted token movement where the approved technical-integrity rules allow it;
- nested formatting structure and parent/child relationships;
- distinction between formatting tags and control directives;
- explicit unsupported or ambiguous constructs.

A multiset alone is insufficient because it loses order and nesting. A sequence alone may be insufficient to represent nested formatting structure. Keep these dimensions separate.

### 5.12 Concept and Term

Concept represents the underlying game/historical meaning.

Concept fields: concept_id, definition, domain, source_evidence_refs, concept_status.

Term represents a language-specific expression for a concept.

Term fields: term_id, concept_id, locale_id, preferred_form, alternatives, forbidden_forms, usage_rule, term_status, effective_from, effective_to.

A concept may have multiple terms by locale or context. One English surface form may map to multiple concepts; surface-word matching alone must not determine concept identity.

### 5.13 TermBinding

Links a translation revision or a span of it to a concept and term.

Fields: term_binding_id, translation_revision_id, concept_id, term_id, span_start, span_end, span_unit, binding_status.

Binding statuses: Suggested, Confirmed, Rejected. Automated suggestions do not become Confirmed without the defined review process.

### 5.14 EvidenceRecord

Stores provenance for claims, decisions, and observations.

Fields: evidence_id, evidence_type, source_reference, locator, observed_content_hash, collected_by, collected_at, confidence, evidence_status, notes.

Evidence types may include source code, in-game UI, official documentation, test result, or reviewer observation. Evidence status should distinguish Observed, Inferred, and Unverified where applicable. Limitations and interpretation must be recorded.

For EU5 v1.4.10 grammar evidence:
- Observed means the construct is present in the inspected source.
- Inferred means repeated source structure suggests a rule.
- Unverified means source inspection does not establish parser/runtime acceptance or semantics.

The grammar evidence and Corpus v0.2 proposal are themselves DRAFT artifacts. They may inform this design but are not approved parser conformance standards.

### 5.15 ReviewDecision

Records a human decision on a specific artifact revision.

Fields: review_decision_id, subject_type, subject_id, decision, reviewer, rationale, evidence_refs, decided_at.

Decisions: Approve, Request Changes, Reject, Defer. Approval applies to an exact revision. A later revision requires a new decision or an explicit inheritance rule.

### 5.16 QARun and QAResult

QARun fields: qa_run_id, qa_profile_id, source_manifest_id, target_manifest_id, tool_version, started_at, completed_at, run_status.

QAResult fields: qa_result_id, qa_run_id, entry_id, revision_id, rule_id, severity, result_status, evidence_payload, disposition.

Severity: Error, Warning, Info, Review Required. Result status: Pass, Fail, Detect, Review Required, Not Applicable.

A QA result records machine or human assessment against a rule. It is not translation approval. A Review Required result remains unresolved until a reviewer records a disposition.

### 5.17 ExportPolicy

Defines a versioned set of rules determining which translation revisions may be included in an export.

Fields: export_policy_id, policy_version, target_locale_id, required_translation_status, required_review_decisions, blocking_qa_severities, allowed_qa_dispositions, terminology_constraints, parser_requirements, encoding_policy, created_at, policy_status.

Policy rules must be explicit and versioned. A policy may allow documented exceptions, but each exception must identify the affected revision, approver, rationale, and scope. No default assumption that all QA warnings are harmless or all QA passes are sufficient.

### 5.18 ExportManifest

Describes a reproducible export of selected translation revisions.

Fields: export_manifest_id, source_build_id, target_locale_id, export_policy_id, exporter_version, included_revision_ids, excluded_revision_ids, exception_refs, output_file_hashes, validation_run_id, exported_at, export_status.

Export lifecycle is distinct:
- **Generated:** files were produced from a recorded selection and policy.
- **Validated:** required structural, encoding, key, and round-trip/reparse checks passed, and all policy gates were satisfied or explicitly excepted.
- **Released:** the Project Owner authorized the exact validated manifest for distribution/use.

A generated or validated export is not automatically released. Export must be deterministic for identical inputs, policy, and exporter version, or document why it cannot be.

## 6. Relationships

- One Project has many GameBuilds and Locales.
- One GameBuild has many FileSnapshots.
- One FileSnapshot has many EntryOccurrences.
- One LocalizationEntry may have many EntryOccurrences across builds and files.
- One LocalizationEntry may have many SourceStringRevisions over time.
- One SourceStringRevision may have many SourceObservations.
- One SourceObservation refers to one source revision and one occurrence; the occurrence identifies the file snapshot/build provenance.
- One SourceStringRevision may have many TranslationRevisions across locales and revision attempts.
- One string revision may have many TechnicalTokenOccurrences and versioned StructuralSignatures.
- TechnicalTokenOccurrences may form parent/child relationships for nested constructs.
- One Concept may have many locale-specific Terms.
- One TranslationRevision may have many TermBindings, ReviewDecisions, and QAResults.
- One QARun has many QAResults.
- One ExportPolicy may govern many ExportManifests.
- One ExportManifest references exact TranslationRevision identifiers, validation evidence, exceptions, and output hashes.
- EvidenceRecord may support multiple artifacts, but each artifact must explicitly reference its evidence.

## 7. Duplicate-key and identity policy

Duplicate handling is occurrence-first and conservative.

For every repeated canonical key, preserve each EntryOccurrence and classify the observed pattern:

1. Same key, same file, same value.
2. Same key, same file, different values.
3. Same key, different files, same value.
4. Same key, different files, different values.
5. Same key across namespaces or file roles, where namespace behavior is known or suspected.

Do not:
- silently collapse occurrences into one row without retaining occurrence records;
- assume first declaration wins;
- assume last declaration wins;
- assume file load order resolves conflicts;
- assume identical values prove the declarations are semantically interchangeable.

The EU5 v1.4.10 English-source survey found no duplicate key names within the inspected source tree. This does not establish how the game loader behaves when duplicates are introduced, nor does it prove the same property for Vietnamese files, mods, or other builds.

Until loader behavior is verified, effective-value resolution is **UNRESOLVED**. A validator may report the collision and evidence; it must not invent a winning value.

## 8. Status model

Do not use one universal status field for every lifecycle.

- Document/specification: Idea, Draft, Pending, Approved, Commissioned, Implemented, Validated.
- Translation: Draft, Pending, Approved, Superseded, Rejected.
- Term: Draft, Pending, Approved, Deprecated.
- Evidence: Observed, Inferred, Unverified.
- QA result: Pass, Fail, Detect, Review Required, Not Applicable.
- Export manifest: Generated, Validated, Released, Rejected.
- Export policy: Draft, Pending, Approved, Deprecated.

Constraints:
1. An Approved translation references a specific source revision and a recorded human ReviewDecision.
2. A source revision change triggers stale-translation assessment; it does not silently reassign or erase prior approval.
3. Draft/Pending terms are not binding terminology.
4. QA Pass does not imply semantic approval.
5. Export eligibility follows an explicit Approved ExportPolicy, not mere existence of a translation or a passing QA run.
6. Generated does not imply Validated; Validated does not imply Released.
7. Superseded records remain queryable.

## 9. Identity, versioning, and change detection

- Candidate entry identity is project_id + canonical_key, pending validation of uniqueness and namespace behavior.
- File path, source value, and line number are provenance, not primary identity.
- Every declaration is preserved as an EntryOccurrence.
- Repeated keys are integrity findings; effective resolution remains unknown until verified against the actual loader.
- Every change to the exact `raw_lexeme` creates a new SourceStringRevision, regardless of whether `parsed_value` changes.
- Parsed equivalence may relate distinct SourceStringRevisions only when established under a named parser/decoding-policy version; it never collapses revision identity or automatically carries forward translation approval or technical QA.
- An observation links a revision to each occurrence/build where it appears.
- A translation edit creates a new TranslationRevision; approved history is not overwritten.
- Key renames, file moves, and relocations are candidate lineage relationships requiring evidence and review.

## 10. Logical integrity constraints

- Every EntryOccurrence references an existing FileSnapshot and LocalizationEntry.
- Every SourceStringRevision references one LocalizationEntry and source locale.
- Every SourceObservation references one SourceStringRevision and one EntryOccurrence; their entry identities must agree.
- Build provenance for a SourceObservation is derived through its EntryOccurrence and the referenced FileSnapshot; it is not stored a second time on the observation.
- Every TranslationRevision references an entry, exact source revision, and target locale; entry identity must agree with the source revision.
- Every token occurrence references exactly one string revision.
- Token raw text, type, multiplicity, nesting, position, span unit, and parse confidence are retained where available.
- Every ReviewDecision references an exact immutable artifact revision.
- Every QAResult references a QARun and exact revision.
- Every ExportManifest references an Approved ExportPolicy, exact translation revision IDs, validation evidence, and output hashes.
- Exceptions to export policy are explicit, bounded, and approved by an authorized reviewer.
- Approved or historically referenced records are not physically deleted; use tombstone, deprecation, or supersession semantics.

No unique project-plus-key constraint may be implemented until source and target uniqueness/namespace rules are confirmed.

## 11. Export eligibility — proposed gate

An export candidate is eligible only when all policy-defined gates are satisfied:

1. **Source binding:** each translation references the exact source revision selected for the target build.
2. **Translation approval:** each included translation revision has Approved status and a human decision tied to that exact revision.
3. **Terminology:** required Approved terminology constraints are satisfied, or a specific exception is recorded.
4. **Technical integrity:** protected constructs, key structure, quote structure, encoding, and file-level requirements pass the approved rule set.
5. **QA disposition:** no blocking Error/Fail/Review Required findings remain unresolved, unless the approved policy explicitly permits a documented exception.
6. **Output validation:** generated files pass parser/reparse and structural validation under a named parser/version; unsupported constructs are not silently treated as valid.
7. **Manifest traceability:** exact source build, target locale, translation revision IDs, policy version, exporter version, output hashes, validation run, and exceptions are recorded.
8. **Release authorization:** the Project Owner explicitly authorizes the exact Validated manifest before it is marked Released.

This is a proposed logical gate, not an approved export policy or implementation commission. The exact severities and required checks remain subject to Project Owner approval.

## 12. Migration and interoperability strategy

If this model is approved and implementation is later commissioned, proceed incrementally:

1. Inventory source/target files and record immutable source manifests.
2. Parse files into FileSnapshots and EntryOccurrences without collapsing duplicate declarations.
3. Establish key uniqueness and namespace behavior from source and target evidence; do not enforce a uniqueness constraint prematurely.
4. Create a new SourceStringRevision for every distinct exact `raw_lexeme`; record parsed equivalence separately under a named parser/decoding-policy version, and link every observation through SourceObservation.
5. Import existing Vietnamese translations as unreviewed candidate TranslationRevisions; do not automatically mark them Approved.
6. Extract technical constructs and signatures using verified grammar evidence and an approved technical-integrity corpus. Keep unsupported constructs explicit.
7. Connect glossary concepts/terms only through stable identifiers and explicit status.
8. Run read-only reconciliation and QA before any export workflow.
9. Define and approve ExportPolicy separately.
10. Validate round-trip/export behavior and game loading separately before production use.

No migration, import, validator, or export implementation is authorized by this draft.

## 13. Physical storage decision

Physical storage remains deferred.

Do not select SQLite, JSON, JSONL, or another store until:
- identity and duplicate semantics are settled;
- revision/observation boundaries are stable;
- token and nested-format representation is validated against source grammar;
- expected query patterns, concurrency, and audit requirements are documented;
- a migration and backup strategy can be evaluated.

A logical model should not be distorted merely to fit an early storage choice.

## 14. Open design questions

1. Does key identity remain project_id + canonical_key across all locales, namespaces, mods, and game builds, or are there loader-specific namespaces?
2. What is the actual EU5 loader's behavior for duplicate keys within a file and across files?
3. Can the selected parser retain raw lexemes, comments, whitespace, escapes, BOM, and reliable file-level byte spans under the v0.3 coordinate contract?
4. Which versioned parser and decoding policy will establish parsed equivalence between distinct SourceStringRevisions, and what evidence is required when equivalence cannot be established?
5. What evidence is sufficient to identify a moved/renamed file or key as a continuation?
6. Are whole-string translation revisions sufficient initially, or is segment-level alignment required?
7. Which nested scopes, formatting tags, and control directives require a tree representation?
8. How should dynamic icon expressions and unsupported bracket constructs be represented without false classification?
9. Should term bindings be manually curated first, with automated suggestions later?
10. Which review and QA conditions are mandatory before export, and who may approve exceptions?
11. What output encoding/BOM/line-ending policy is required for Vietnamese localization files, distinct from the observed English-source convention?
12. Which storage technology best supports the approved logical model and operational requirements?

Resolve these through evidence and design review before physical schema implementation.

## 15. Acceptance criteria

- [ ] Logical entry identity is separate from file occurrence and text revision.
- [ ] Key identity scope is explicitly provisional until source/target namespace evidence is sufficient.
- [ ] Source content revisions are separate from build/file observations.
- [ ] Duplicate declarations are preserved as distinct occurrences; effective loader resolution is not guessed.
- [ ] Every translation links to an exact source revision and locale.
- [ ] Token identity, multiplicity, order, nesting, context, and span units can be represented.
- [ ] Formatting tags and control directives are distinct token categories.
- [ ] Evidence distinguishes observed, inferred, and unverified claims.
- [ ] Terminology concepts are separate from locale-specific terms and usage.
- [ ] Evidence and review decisions attach to exact artifact revisions.
- [ ] QA results are reproducible and do not imply semantic approval.
- [ ] Export eligibility is governed by a versioned policy and separates Generated, Validated, and Released.
- [ ] Export manifests identify exact translation revisions, validation evidence, exceptions, and output hashes.
- [ ] Physical storage choice remains deferred until logical semantics are stable.
- [ ] Approval of this design does not imply implementation or localization-file modification.

## 16. Change history

| Version | Date | Status | Change |
|---|---|---|---|
| 0.1 | 2026-12-31 | DRAFT — superseded by proposal v0.2 | Initial conceptual and logical localization data model. Retained in Git history. |
| 0.2 | 2026-12-31 | DRAFT — superseded by proposal v0.3 | Added SourceObservation; separated content revisions from observations; formalized duplicate occurrence policy; expanded nested technical-token representation; distinguished formatting tags from control directives; introduced versioned ExportPolicy and Generated/Validated/Released gates; incorporated source-grammar evidence with explicit confidence boundaries. |
| 0.3 | 2026-12-31 | DRAFT — superseded by proposal v0.4 | Defined lossless raw_lexeme versus decoded parsed_value and separate lexical/parsed hashes; removed ambiguous raw_value; made build provenance derivable rather than duplicated on SourceObservation; defined file-level source spans as half-open raw-byte offsets including BOM. |
| 0.4 | 2026-12-31 | DRAFT | Established that every distinct exact raw_lexeme creates a new SourceStringRevision; separated parsed equivalence from revision identity and prohibited automatic transfer of translation approval or technical QA across lexical revisions. |
