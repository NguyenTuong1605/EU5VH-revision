# EU5VH Glossary Foundation

**Version:** Draft 0.3  
**Status:** DRAFT — not approved  
**Source baseline:** Europa Universalis V localization 1.4.10 (to be verified against source files)  
**Last updated:** 2026-12-31

## Purpose

This directory defines the terminology-management foundation for the Vietnamese localization of Europa Universalis V. It is a shared reference for human translators, reviewers, and AI agents.

The glossary is a living project artifact. It must evolve with verified game terminology and source-version changes while preserving decision history.

## Current status

- Architecture and policies: Draft.
- Initial term register: Draft.
- Context-sensitive terms: Pending Review.
- Approved terms: 0.
- Localization files changed by this foundation: none.

A term's presence in this repository does not make it Approved. Commit status and terminology approval are separate concepts.

## Information model

The glossary separates three entities:

1. **Concept** — the game concept or meaning being represented.
2. **Term** — an English source expression that refers to a concept.
3. **Translation** — a Vietnamese rendering selected for a defined context.

One concept may be expressed by multiple English terms. A term may have contextual translations only when the context and selection rule are explicitly recorded.

## Files

- `EU5_GLOSSARY.csv` — machine-readable initial term register.
- `EU5_GLOSSARY.md` — human-readable register and terminology notes.
- `GLOSSARY_SCHEMA.yaml` — record structure and controlled statuses.
- `GLOSSARY_REVIEW_QUEUE.md` — unresolved terminology and evidence requirements.
- `policies/translation_policy.md` — baseline translation policies.
- `GLOSSARY_CHANGELOG.md` — change history.

## Status lifecycle

`Proposed → Draft → Pending Review → Approved → Deprecated`

- **Proposed:** a term has been identified but has no reviewed translation proposal.
- **Draft:** a provisional Vietnamese rendering and usage rule have been proposed.
- **Pending Review:** evidence, game-mechanic context, or linguistic review is still required.
- **Approved:** an authorized project decision has accepted the term for standard use.
- **Deprecated:** no longer recommended; retain the record and document its replacement.

Do not promote a term to Approved based only on frequency, intuition, or an earlier translation.

## Evidence and versioning

Before approval, record relevant source keys and the exact source version inspected. Prefer direct localization keys and in-game mechanic context. If evidence is unavailable, leave the field empty and keep the term unapproved.

When a source update changes meaning or usage, create a review entry rather than silently overwriting a previous decision.

## Scope and safety

This foundation does not authorize:
- edits to game localization files;
- bulk replacement of existing translations;
- deletion of keys or files;
- automatic promotion of terms to Approved;
- merging this branch into `main`.

All initial entries are proposals pending source-context verification.
