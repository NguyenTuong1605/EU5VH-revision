# Localization Data Model

- Document ID: EU5VH-DATA-001
- Version: 0.1
- Status: DRAFT
- Owner: Project Owner
- Depends on: EU5VH-GOV-001 v0.1 (APPROVED)
- Last updated: 2026-12-31

> This is a conceptual and logical design proposal. It does not authorize database implementation, migration, automated translation, validator implementation, or modification of localization YAML files.

## 1. Purpose

Define a durable model for EU5 localization data across source game versions, target locales, translation revisions, terminology, technical tokens, evidence, and quality checks.

The model must preserve stable entry identity, exact source provenance, independent source and translation histories, technical token integrity, terminology governance, reproducible validation, and export traceability.

## 2. Design principles

1. Identity is not content: an entry, a file occurrence, a source revision, and a translation revision are distinct records.
2. Source snapshots are immutable evidence. Changes create new revisions rather than overwriting prior evidence.
3. Every translation belongs to an explicit target locale and exact source revision.
4. Technical structure is represented independently from human-readable text.
5. Raw source text and encoding are preserved. Normalized comparison values are derived and traceable.
6. Statuses are explicit and domain-specific; Draft is never implicitly Approved.
7. Evidence is attached to the claim or decision it supports.
8. Format adapters are replaceable; the internal model is not tied to YAML.
9. History is append-oriented. Superseded records remain auditable.
10. Automated checks provide evidence, not semantic approval.

## 3. Scope

Included: project/build/locale metadata; file snapshots; localization entry identity; source and translation revisions; technical tokens and structural signatures; terminology concepts and terms; evidence; review decisions; QA runs/results; export manifests.

Excluded from v0.1: physical database choice, schema migrations, runtime loading, translation memory algorithms, machine translation, automated YAML repair, editor UI, validator implementation, release packaging.

## 4. Conceptual architecture

    Project
      ├── GameBuild
      ├── Locale
      └── Dataset
           ├── FileSnapshot
           │    └── EntryOccurrence ── LocalizationEntry
           │                             ├── SourceStringRevision
           │                             └── TranslationRevision [per locale]
           ├── Terminology: Concept ── Term [per locale]
           ├── EvidenceRecord
           ├── ReviewDecision
           ├── QARun ── QAResult
           └── ExportManifest

This is a conceptual diagram, not a physical schema.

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
Represents one imported file at one source build and path.

Fields: file_snapshot_id, game_build_id, relative_path, file_role, locale_id, encoding, bom_present, content_hash, parser_status, parser_version, imported_at.

A moved or renamed file creates a new snapshot. File continuity must be represented separately and supported by evidence.

### 5.5 LocalizationEntry
Represents logical localization identity, not text.

Fields: entry_id, project_id, canonical_key, namespace, identity_scope, lifecycle_status, created_at.

Proposed identity rule: project plus canonical key, subject to validation of EU5 key uniqueness. File path is provenance, not identity. Suspected renames are candidate relationships requiring evidence; similarity alone does not prove identity.

### 5.6 EntryOccurrence
Connects an entry to a particular file snapshot and source location.

Fields: occurrence_id, entry_id, file_snapshot_id, source_span, occurrence_index, parser_record_id.

This preserves duplicate-key occurrences rather than silently collapsing them.

### 5.7 SourceStringRevision
Represents the exact source value observed for an entry.

Fields: source_revision_id, entry_id, occurrence_id, source_locale_id, raw_value, raw_lexeme, normalized_value, value_hash, first_seen_build_id, last_seen_build_id, supersedes_revision_id, observed_at.

Keep parsed value and raw lexical representation when the parser can retain both. They support different comparisons.

### 5.8 TranslationRevision
Represents one proposed or accepted translation of one exact source revision for one target locale.

Fields: translation_revision_id, entry_id, source_revision_id, target_locale_id, translated_value, status, author_or_agent, created_at, supersedes_translation_revision_id, rationale, review_decision_id.

A translation must reference the exact source revision it addresses. If the source changes, the prior translation is not silently rebound; it becomes potentially stale and requires assessment.

### 5.9 TechnicalTokenOccurrence
Represents a protected technical construct in a source or translation revision.

Fields: token_occurrence_id, string_revision_type, string_revision_id, token_type, raw_token, ordinal, span_start, span_end, token_context, parse_confidence.

Initial token types: scope/variable, dollar placeholder, format tag, icon, newline, escaped quote. Preserve token identity and position. Comparison may permit movement where grammar allows, but must still enforce identity and required multiplicity. Do not reduce integrity to an unordered set.

### 5.10 StructuralSignature
A derived, versioned representation for structural comparison.

Fields: signature_id, string_revision_type, string_revision_id, signature_schema_version, parser_version, token_sequence, token_multiset, formatting_tree, newline_pattern, quote_structure, signature_hash.

A signature is derived evidence, not a replacement for raw text or token records. It must be reproducible using a named parser and schema version.

### 5.11 Concept and Term
Concept represents the underlying game/historical meaning.

Concept fields: concept_id, definition, domain, source_evidence_refs, concept_status.

Term represents a language-specific expression for a concept.

Term fields: term_id, concept_id, locale_id, preferred_form, alternatives, forbidden_forms, usage_rule, term_status, effective_from, effective_to.

A concept may have multiple terms by locale or context. One English surface form may map to multiple concepts; surface-word matching alone must not determine concept identity.

### 5.12 TermBinding
Links a translation revision or a span of it to a concept and term.

Fields: term_binding_id, translation_revision_id, concept_id, term_id, span_start, span_end, binding_status.

Binding statuses: Suggested, Confirmed, Rejected. This supports terminology checks without assuming every occurrence can be resolved automatically.

### 5.13 EvidenceRecord
Stores provenance for claims, decisions, and observations.

Fields: evidence_id, evidence_type, source_reference, locator, observed_content_hash, collected_by, collected_at, confidence, notes.

Evidence types may include source code, in-game UI, official documentation, test result, or reviewer observation. Limitations and interpretation must be recorded.

### 5.14 ReviewDecision
Records a human decision on a specific artifact revision.

Fields: review_decision_id, subject_type, subject_id, decision, reviewer, rationale, evidence_refs, decided_at.

Decisions: Approve, Request Changes, Reject, Defer. Approval applies to an exact revision. A later revision requires a new decision or an explicit inheritance rule.

### 5.15 QARun and QAResult
QARun fields: qa_run_id, qa_profile_id, source_manifest_id, target_manifest_id, tool_version, started_at, completed_at, run_status.

QAResult fields: qa_result_id, qa_run_id, entry_id, revision_id, rule_id, severity, result_status, evidence_payload, disposition.

Severity: Error, Warning, Info, Review Required. Result status: Pass, Fail, Detect, Review Required, Not Applicable. A QA finding is not translation approval.

### 5.16 ExportManifest
Describes a reproducible export of selected translation revisions.

Fields: export_manifest_id, source_build_id, target_locale_id, selection_policy, exporter_version, included_revision_ids, output_file_hashes, exported_at, export_status.

Export must be deterministic for identical inputs, policy, and exporter version, or document why it cannot be.

## 6. Relationships

- One Project has many GameBuilds and Locales.
- One GameBuild has many FileSnapshots.
- One FileSnapshot has many EntryOccurrences.
- One LocalizationEntry may have many EntryOccurrences across builds and files.
- One LocalizationEntry may have many SourceStringRevisions over time.
- One SourceStringRevision may have many TranslationRevisions across locales and revision attempts.
- One string revision may have many TechnicalTokenOccurrences and versioned StructuralSignatures.
- One Concept may have many locale-specific Terms.
- One TranslationRevision may have many TermBindings, ReviewDecisions, and QAResults.
- One QARun has many QAResults.
- One ExportManifest references exact TranslationRevision identifiers and output files.
- EvidenceRecord may support multiple artifacts, but each artifact must explicitly reference its evidence.

## 7. Status model

Do not use one universal status field for every lifecycle.

- Document/specification: Idea, Draft, Pending, Approved, Commissioned, Implemented, Validated.
- Translation: Draft, Pending, Approved, Superseded, Rejected.
- Term: Draft, Pending, Approved, Deprecated.
- QA result: Pass, Fail, Detect, Review Required, Not Applicable.
- Export: Draft, Generated, Validated, Released.

Constraints:
1. An Approved translation references a specific source revision and a recorded human ReviewDecision.
2. A source revision change triggers stale-translation assessment; it does not silently reassign or erase prior approval.
3. Draft/Pending terms are not binding terminology.
4. QA Pass does not imply semantic approval.
5. Export eligibility follows an explicit policy, not mere existence of a translation.
6. Superseded records remain queryable.

## 8. Identity, versioning, and change detection

- Entry identity is based on the canonical key only after uniqueness scope is validated.
- File path, source value, and line number are provenance, not primary identity.
- Duplicate keys are separate occurrences and data-integrity findings.
- A changed source value creates a new SourceStringRevision.
- A translation edit creates a new TranslationRevision; approved history is not overwritten.
- Key renames, file moves, and relocations are candidate lineage relationships requiring evidence and review.

The exact revision boundary for identical values across builds remains an open design question.

## 9. Logical integrity constraints

- Every EntryOccurrence references an existing FileSnapshot and LocalizationEntry.
- Every SourceStringRevision references an entry and source occurrence.
- Every TranslationRevision references an entry, source revision, and target locale.
- Every token occurrence references exactly one string revision.
- Token raw text and type are retained; position indexing is declared.
- Every ReviewDecision references an exact immutable artifact revision.
- Every QAResult references a QARun.
- Every ExportManifest records exact translation revision IDs and output hashes.
- Approved or historically referenced records are not physically deleted; use tombstone, deprecation, or supersession semantics.

A unique project-plus-key constraint must not be implemented until source uniqueness rules are confirmed.

## 10. Illustrative records

Examples only; not repository records or approved terminology.

Localization entry:

    {
      "entry_id": "entry:eu5:COUNTRY_DISPOSITION",
      "project_id": "EU5VH",
      "canonical_key": "COUNTRY_DISPOSITION",
      "identity_scope": "project_key",
      "lifecycle_status": "active"
    }

Translation revision:

    {
      "translation_revision_id": "tr:example:0001",
      "entry_id": "entry:eu5:COUNTRY_DISPOSITION",
      "source_revision_id": "src:example:1.4.10:0001",
      "target_locale_id": "vi-VN",
      "translated_value": "Thái độ quốc gia",
      "status": "Draft",
      "supersedes_translation_revision_id": null
    }

## 11. Migration and interoperability strategy

If this model is approved, implementation should proceed incrementally:

1. Inventory source/target files and record source manifests.
2. Parse files into immutable FileSnapshots and EntryOccurrences.
3. Establish key uniqueness and duplicate handling from source evidence.
4. Import source revisions without changing source files.
5. Import existing Vietnamese translations as unreviewed candidate TranslationRevisions; do not automatically mark them Approved.
6. Extract tokens and signatures using verified grammar evidence and the approved technical-integrity corpus.
7. Connect glossary concepts/terms only through stable identifiers and explicit status.
8. Generate a read-only reconciliation report before any export workflow.
9. Validate round-trip/export behavior separately before production use.

No migration or import is authorized by this draft.

## 12. Open design questions

1. Are keys globally unique across EU5 localization files, or can namespace/file context be part of identity?
2. How does the actual EU5 parser/game handle duplicate keys within one file and across files?
3. Can the selected parser retain raw lexemes, comments, whitespace, escapes, and source spans?
4. Should identical values across builds share one SourceStringRevision with multiple observations, or have build-bound revisions?
5. What evidence is sufficient to identify a moved/renamed file as a continuation?
6. Are whole-string translation revisions sufficient initially, or is segment-level alignment required?
7. Which nested scopes/format tags require tree structure rather than flat token occurrences?
8. Should term bindings be manually curated first, with automated suggestions later?
9. Should the first implementation use versioned JSON/JSONL, SQLite, or another store?
10. Which review and QA conditions are mandatory before export?

Resolve these through evidence and design review before physical schema implementation.

## 13. Acceptance criteria

- [ ] Logical identity is separate from file occurrence and text revision.
- [ ] Source and translation histories are independently preserved.
- [ ] Every translation links to an exact source revision and locale.
- [ ] Token identity, multiplicity, order, and context can be represented without conflation.
- [ ] Terminology concepts are separate from locale-specific terms and usage.
- [ ] Evidence and review decisions attach to exact artifact revisions.
- [ ] QA results are reproducible and do not imply semantic approval.
- [ ] Export manifests identify exact translation revisions and output hashes.
- [ ] Open correctness questions are resolved or explicitly deferred with accepted risk.
- [ ] Approval of this design does not imply implementation or localization-file modification.

## 14. Change history

| Version | Date | Status | Change |
|---|---|---|---|
| 0.1 | 2026-12-31 | DRAFT | Initial conceptual and logical localization data model. |
