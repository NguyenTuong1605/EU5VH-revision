# Localization Data Model Architecture

- **Document ID:** EU5VH-LDM-001
- **Version:** 0.1
- **Status:** APPROVED
- **Owner:** Project Owner
- **Applies to:** `NguyenTuong1605/EU5VH-revision`
- **Depends on:** EU5VH-GOV-001 v0.1 (APPROVED); EU5VH-TECH-001 v0.1 (APPROVED)
- **Related proposal:** EU5VH-DATA-001 v0.4 (DRAFT; PR #5)
- **Last updated:** 2026-12-31

> This document defines a proposed logical architecture. It does not authorize physical schema implementation, migration, parser/validator development, automated translation, export implementation, or changes to localization source files.

## 1. Purpose

Establish a durable, auditable, storage-neutral architecture for managing EU5 localization source data, translations, terminology, technical integrity, evidence, review, validation, and release.

The architecture must preserve exact source provenance and history while allowing linguistic decisions and technical validation to evolve independently.

## 2. Governing principles

1. **Identity is not content.** A logical localization entry, a physical file occurrence, an exact source-string revision, and a translation revision are distinct records.
2. **Raw source is authoritative evidence.** Parsed values and token observations are derived representations; they never replace the exact captured source bytes or lexeme.
3. **Immutable history.** New source observations, revisions, reviews, approvals, and validation runs are appended. Historical records are not silently overwritten.
4. **Exact source binding.** A translation revision is bound to one exact source revision and one target locale.
5. **Preserve duplicates.** Every declaration occurrence is retained. Effective loader precedence is not inferred from lexical source inspection.
6. **Separate linguistic and technical quality.** Translation approval and technical validation are independent decisions.
7. **Evidence carries provenance.** Claims about syntax, meaning, mechanics, history, and runtime behavior identify their evidence and confidence boundary.
8. **Storage neutrality.** The logical model must not depend on JSON, SQLite, PostgreSQL, or another physical store.
9. **Replaceable format adapters.** YAML parsing and export are adapters around the model, not the model itself.
10. **No implicit authority.** Draft proposals, automated suggestions, successful checks, and generated exports do not become approved by implication.

## 3. Architectural boundaries

The model is organized into three cooperating domains.

### 3.1 Source and technical structure

Responsible for identifying what the game source contains and preserving where and how it was observed.

Principal records:
- `GameBuild`
- `FileSnapshot`
- `LocalizationEntry`
- `EntryOccurrence`
- `SourceStringRevision`
- `SourceObservation`
- `TechnicalTokenOccurrence`
- `StructuralSignature`

This domain preserves exact source provenance, lexical revisions, physical occurrences, and derived technical structure.

### 3.2 Linguistic and translation data

Responsible for language-specific expressions and the translation work bound to source content.

Principal records:
- `Locale`
- `Concept`
- `Term`
- `TermBinding`
- `TranslationRevision`
- `TranslationMemoryEntry` (future logical capability; not an implementation requirement in this Foundation)

Concepts represent meanings; terms represent locale-specific expressions. A translation is not merely a replacement string: it is a revision addressing an exact source revision in a target locale.

### 3.3 Governance and quality

Responsible for recording evidence, human decisions, technical checks, policy gates, and release traceability.

Principal records:
- `EvidenceRecord`
- `ReviewDecision`
- `QARun`
- `QAResult`
- `ExportPolicy`
- `ExportManifest`

This domain records who decided what, against which exact artifact revision, using which evidence and validation profile.

### 3.4 Project, Dataset, and identity context

`Project` and `Dataset` are not silently omitted or replaced by this Foundation:

- `Project` is the contextual/administrative unit that owns localization work, locales, releases, and governance boundaries. It is defined and required in EU5VH-DATA-001 v0.4, but this Foundation does not replace or approve the proposal.
- `Dataset` is a logical collection boundary for files and derived records. It provides scope for imports, snapshots, observations, QA, and exports. Its precise cardinality and lifecycle remain unresolved by the authoritative material.
- `GameBuild` identifies the upstream source snapshot context; it is separate from a Project and from a Dataset.
- `FileSnapshot` belongs to a GameBuild and a concrete file path, and may also be assigned to a Dataset where dataset membership is established.
- `Locale` identifies a language/locale within Project and Dataset context; a filename suffix is not Locale identity.

The current Foundation does not promote `Project` or `Dataset` into canonical implementation entities. It records that both are contextual logical concepts required by the v0.4 proposal and that a later specification must define their exact entities, identity fields, and cardinalities. Unresolved relationships must not be inferred:

```text
Project
  ├── GameBuild
  ├── Locale
  └── Dataset (membership/cardinality unresolved)
       ├── FileSnapshot
       ├── LocalizationEntry (scope/cardinality unresolved)
       └── governance/QA/export records (scope unresolved)
```

`LocalizationEntry` identity must include the Project context. Dataset membership is collection/provenance scope by default and is not an identity component; it may become part of identity only through an explicit, approved identity policy supported by namespace and collision evidence. A key alone is never a universal permanent identifier. Project/entry scoping remains unresolved until the key, namespace, mod, build, and dataset uniqueness rules are evidenced.

## 4. Logical data flow

```text
GameBuild
  └── FileSnapshot
        └── EntryOccurrence ───── LocalizationEntry
                 │                       │
                 └── SourceObservation ─ SourceStringRevision
                                             │
                         ┌───────────────────┴──────────────────┐
                         │                                      │
                TechnicalTokenOccurrence                 TranslationRevision
                StructuralSignature                      (per target Locale)
                                                               │
                                                     Concept / TermBinding

EvidenceRecord ── supports observations, claims, reviews and findings
EvidenceLink ── typed trace from EvidenceRecord to exact subject and scope
ReviewDecision ── records human decisions on exact revisions
QARun ── QAResult ── records technical/quality assessment
ExportPolicy ── ExportManifest ── records controlled output and release state
```

The diagram is conceptual. It does not prescribe tables, JSON documents, foreign-key implementation, or a parser architecture.

`EvidenceRecord` is the provenance-bearing evidence object. `EvidenceLink` (also termed a logical evidence relationship) is a typed relationship that identifies the exact subject, subject revision or policy, supported claim/observation/finding/decision, scope, provenance/locator, and polarity. It is not a competing alias for `EvidenceRecord`.

## 5. Identity and revision boundaries

The following distinctions are mandatory:

| Concern | Logical record | Meaning |
|---|---|---|
| Logical item | `LocalizationEntry` | The continuing localization identity; not a raw key string alone |
| Physical declaration | `EntryOccurrence` | One declaration in one captured file |
| Captured file | `FileSnapshot` | Exact file artifact at a path and build |
| Source content | `SourceStringRevision` | One exact lexical source-string representation |
| Observation | `SourceObservation` | A source revision observed at a particular occurrence |
| Translation | `TranslationRevision` | One target-locale translation of one exact source revision |

A key, path, line number, or displayed value must not be used as a universal permanent identifier without a separately approved identity policy.

**Accepted source-revision rule:** every change to the exact `raw_lexeme` creates a new `SourceStringRevision`, even when the decoded `parsed_value` is unchanged. Parsed equivalence may be recorded separately under a named parser/decoding policy; it does not merge revision identity or automatically transfer translation approval or technical QA. This decision was explicitly accepted by the Project Owner in the PR #5 discussion and is incorporated in the v0.4 proposal.

## 6. Relationship to existing project standards and proposals

- EU5VH-GOV-001 v0.1 is the approved repository governance baseline.
- EU5VH-TECH-001 v0.1 is the approved technical-integrity specification.
- EU5VH-GRAMMAR-EVIDENCE-001 is DRAFT source-observation evidence. It does not establish EU5 runtime-parser conformance.
- Technical Integrity Corpus v0.2 has been approved with its recorded limitations; that approval does not prove runtime parser behavior.
- EU5VH-DATA-001 v0.4 in PR #5 is a DRAFT conceptual/logical proposal. Its accepted `raw_lexeme` revision-identity decision is carried forward, but the PR itself is not thereby approved.

The Foundation documents modularize and clarify the logical model. They must not silently contradict the detailed v0.4 proposal. Any unresolved naming or semantic conflict must be recorded for owner decision rather than resolved by an implementation assumption.

## 7. Storage neutrality and implementation boundary

The logical model is independent of its eventual physical representation. JSON/JSONL may be evaluated as interchange formats; SQLite or PostgreSQL may be evaluated as stores. No choice is made here.

This Foundation does not authorize:
- physical schemas, JSON Schemas, SQL DDL, migrations, or database setup;
- source imports, mass ingestion, or translation-memory population;
- parser, tokenizer, validator, importer, exporter, or runtime integration;
- UI, API, automation, or CI/workflow changes;
- localization `.yml` modifications.

Each requires a separate design decision and explicit commission.

## 8. Design invariants

1. Exact source bytes and exact source lexemes remain recoverable.
2. Every occurrence remains individually traceable.
3. Every translation revision references one exact source revision and target locale.
4. A source lexical change creates a new source revision.
5. Parsed equivalence never collapses source revision identity.
6. Technical token observations are derived and versioned; raw source remains authoritative.
7. Linguistic approval and technical validation remain independent.
8. Evidence, reviews, validation runs, and release manifests retain historical identity.
9. Unknown or unsupported syntax is preserved and surfaced, not silently discarded.
10. No runtime behavior is claimed without runtime evidence.

## 9. Open decisions

The following remain unresolved and must not be guessed during implementation:

- exact cardinalities and identity fields for `Project` and `Dataset`;
- whether `LocalizationEntry` identity is project-wide or additionally dataset/namespace scoped;
- final logical identity scope across locales, namespaces, mods, and game builds;
- actual duplicate-key resolution behavior of the EU5 loader;
- selected parser and verified decoding policy;
- exact string-level span coordinate convention and parser fidelity;
- segment-level translation alignment requirements;
- physical storage and backup strategy;
- approved export policy, exception authority, and release procedure;
- whether and when Translation Memory becomes an implemented capability.

## 10. Shared terminology and semantic conventions

The following terms are related but not interchangeable:

- **source revision** means a distinct `SourceStringRevision` with exact `raw_lexeme` identity;
- **string revision** is a general reference to either an exact `SourceStringRevision` or an exact `TranslationRevision`;
- **technical validation** means assessment of technical structure or integrity under a named rule/profile and tool context;
- **QA** means the complete quality-assessment record, including scope, profile/rule, tool, result, severity, findings, and disposition;
- **evidence status** describes the strength or conflict of evidence for a specific claim or observation, not approval or validity;
- **release eligibility** means whether an exact candidate satisfies a versioned release policy;
- **manifest lifecycle** describes processing of a specific `ExportManifest`: `Generated`, `Validated`, `Released`, `Rejected`, or `Withdrawn`;
- **Unknown** means the model cannot safely classify or verify the syntax/content;
- **Review Required** means the result cannot safely be decided and requires explicit disposition.

`Unknown` and `Review Required` must not be inferred from a value, and neither status means a construct is accepted or rejected. Release eligibility and manifest lifecycle remain separate dimensions. `Observed`, `Supported`, and other evidence statuses also do not imply approval or release.

The complete terminology list is normative across all Foundation documents.

## 11. Acceptance criteria

- [ ] The three architectural domains and their responsibilities are clear.
- [ ] Logical identity, occurrence, file artifact, source revision, observation, and translation revision are distinct.
- [ ] The accepted raw-lexeme revision rule is explicit.
- [ ] Duplicate occurrences and unresolved loader behavior are preserved.
- [ ] Storage neutrality and implementation exclusions are explicit.
- [ ] Governance and evidence boundaries are consistent with approved repository standards.
- [ ] All unresolved decisions are visible and not silently converted into requirements.
- [ ] Project and Dataset scope are explicitly distinguished from LocalizationEntry identity and unresolved cardinalities are visible.
- [ ] Evidence relationships are typed, exact, scoped, and traceable to provenance.
- [ ] Release eligibility and ExportManifest lifecycle are separate.
- [ ] Review decisions and QA assessments are scoped by subject/revision and policy/context.
- [ ] Negative-test N01–N15 are covered by explicit foundation rules.
- [ ] Shared terminology is used consistently across all four Foundation documents.

## 12. Change history

| Version | Date | Status | Change |
|---|---|---|---|
| 0.1 | 2026-12-31 | APPROVED | Project Owner approved Foundation v0.1. |
| 0.1 | 2026-12-31 | DRAFT | Initial storage-neutral architecture foundation. |
| 0.1 | 2026-12-31 | DRAFT | Final editorial correction: aligned the shared manifest-lifecycle vocabulary with the governed Withdrawn state. |
| 0.1 | 2026-12-31 | DRAFT | Final semantic correction: aligned Dataset identity treatment with the explicit Project-level rule and evidence threshold. |
| 0.1 | 2026-12-31 | DRAFT | Clarified Project/Dataset scope, evidence relationships, independent lifecycle boundaries, shared terminology, negative-test coverage, and acceptance criteria. |
