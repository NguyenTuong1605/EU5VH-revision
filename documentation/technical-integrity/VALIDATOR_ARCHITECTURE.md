# EU5VH — Technical Integrity Validator Architecture

- Document ID: EU5VH-TECH-002
- Version: 0.1
- Status: DRAFT
- Workstream: A — Technical Integrity
- Depends on: EU5-TECH-001 v0.1 (APPROVED)

> This document is an architectural proposal only. It does not authorize implementation, bulk correction, localization migration, or CI integration.

## 1. Objective

Define a deterministic, read-only validator architecture for comparing EU5 English source localization strings with Vietnamese strings while permitting legitimate Vietnamese grammatical reordering.

The validator separates:
- structural integrity of keys, strings and dynamic constructs;
- classification of differences as PASS, FAIL, DETECT or REVIEW_REQUIRED.

Textual equality is not the definition of correctness.

## 2. Pipeline

Source .yml + Vietnamese .yml
→ File Discovery → Encoding Check → Localization Parser
→ Key/Value Records → Token Extractors → Signature Builder
→ Pairwise Comparison → Difference Classifier → Machine-readable Report

Parser diagnostics, duplicate-key findings and unsupported syntax must remain visible throughout the pipeline.

## 3. Component boundaries

### File Discovery
- Discover source and target localization files.
- Preserve relative paths.
- Record game version, commit/archive identifier and input hashes.
- Detect missing and extra files without modifying them.

### Encoding Layer
- Detect UTF-8 and BOM state.
- Preserve raw bytes as evidence.
- Detect invalid byte sequences.
- Never normalize away evidence.

### Localization Parser
- Parse localization keys and version markers.
- Identify complete quoted values.
- Handle escaped quotes according to verified EU5 grammar.
- Preserve source locations.
- Detect duplicate keys.
- Refuse to guess unsupported grammar.

The parser grammar must be based on the source-evidence work assigned to Copilot and subsequently reviewed.

### Token Extractors
Use independent structured extractors for:
- SCOPE_OR_VARIABLE
- DOLLAR_PLACEHOLDER
- FORMAT_TAG
- ICON
- NEWLINE
- ESCAPED_QUOTE.

Extractors must retain the raw token and source span. Normalization must never erase meaningful syntax.

### Signature Builder
Generate independent signatures for:
- key;
- quote/string structure;
- scope/variable identity and order;
- dollar-placeholder identity and order;
- formatting structure and nesting;
- icon identity and order;
- newline sequence;
- escaped quotes;
- parser status.

Do not collapse all signatures into one opaque hash.

### Comparison Engine
Compare source and target records by key and distinguish:
- identical token;
- token moved;
- token duplicated;
- token missing;
- token mutated;
- unsupported construct;
- parser failure.

Token identity and token position must be evaluated separately where movement is permitted.

### Difference Classifier
Outputs:
- PASS
- FAIL
- DETECT
- REVIEW_REQUIRED.

A raw difference is not automatically a FAIL.

## 4. Findings model

Minimum fields:
- issue_id
- file_path
- localization_key
- source_version
- issue_type
- severity
- confidence
- source_value
- vietnamese_value
- expected_signature
- actual_signature
- detected_difference
- classification
- review_status
- reviewer
- resolution
- validation_result.

Recommended provenance fields:
- validator_version
- ruleset_version
- corpus_version
- source_hash
- target_hash
- source_span
- target_span
- evidence_reference
- timestamp.

## 5. Rule engine

### R1 — Structural preservation
Exact preservation of keys, bracketed dynamic tokens, dollar placeholder identifiers/modifiers, formatting delimiters/tag names, icons and required escape sequences.

### R2 — Permitted movement
Permit token movement only for constructs whose grammar and semantic association have been verified.

### R3 — Parser safety
Malformed string boundaries, unsupported escapes and unsupported constructs are high-risk and may require REVIEW_REQUIRED until parser behavior is established.

### R4 — Duplicate keys
Duplicate keys are structural findings and must never be silently ignored. Final severity remains subject to EU5 parser verification.

### R5 — Encoding
Invalid encoding is a deterministic failure. BOM differences are detected separately until runtime/tooling behavior is established.

## 6. Corpus-driven development

Required sequence:
1. Synthetic Corpus v0.1.
2. Source-derived Corpus v0.2.
3. Parser grammar verification.
4. Validator prototype.
5. Regression suite.
6. Repository-wide dry run.
7. Human review of findings.
8. Only then consider bounded remediation.

Every corpus case must report expected and actual outcomes. A corpus mismatch blocks validator acceptance.

## 7. CLI and report contract — PROPOSED

Proposed commands:
- eu5vh-tech validate --source <dir> --target <dir> --game-version 1.4.10
- eu5vh-tech corpus --cases test_cases_v0.2.json
- eu5vh-tech report --input <run.json>.

Proposed report directory:
reports/technical-integrity/<run-id>/
- manifest.json
- findings.json
- summary.json
- diagnostics.txt

The implementation language, package structure and CLI name remain Pending Review.

## 8. Determinism and provenance

Every run should record validator version, ruleset version, corpus version, game source version, source identifier, source/target hashes, timestamp, configuration and parser grammar version.

Repeated validation with identical inputs and configuration must produce equivalent findings.

## 9. Safety boundaries

The Validator Prototype must be read-only.

It must not:
- rewrite localization .yml files;
- delete or add keys;
- rename files;
- alter glossary entries;
- commit changes;
- open remediation PRs automatically.

Remediation is a separate commissioned workflow.

## 10. Acceptance gates

The prototype is not ready for repository-wide use until:
1. v0.1 fixtures produce expected outcomes.
2. Accepted v0.2 fixtures produce expected outcomes.
3. Unsupported syntax is handled as specified.
4. Duplicate-key behavior is explicitly tested.
5. Parser diagnostics retain source locations.
6. Token mutation, loss and duplication are distinguished from movement.
7. Findings are deterministic across repeated runs.
8. Raw source/target evidence is retained.
9. No localization files are modified during validation.
10. Textual differences are not treated as errors merely because they differ.

## 11. Open questions

Pending source/parser evidence:
- exact nested scope and function-argument grammar;
- full formatting-tag grammar and nesting rules;
- dollar-placeholder modifier grammar;
- BOM runtime significance;
- duplicate-key parser behavior;
- semantic rules governing token movement and association;
- dynamic constructs not covered by the current seven-category taxonomy.

These questions must not be silently encoded as deterministic validator rules.

## 12. Status

**DRAFT v0.1**

This document requires review after EU5 localization grammar evidence and Technical Integrity Corpus v0.2 are available.

No Validator implementation is commissioned by this document.