# EU5VH-COMMISSION-WA-A2-001 — TEC-02 Key-level Inventory and Drift Tooling

- **Commission ID:** EU5VH-COMMISSION-WA-A2-001
- **Version:** 0.1
- **Status:** APPROVED — COMMISSIONED
- **Date prepared:** 2027-01-01
- **Commission authority:** Project Owner
- **Parent Commission:** EU5VH-COMMISSION-ORA-CORRECTION-001 v0.1
- **Workstream:** A — Technical Readiness
- **Criterion:** TEC-02 (key-level inventory and drift)
- **Repository:** `NguyenTuong1605/EU5VH-revision`
- **Design constraints:** TEC-02 v0.4; EU localization syntax and existing repository governance
- **Planning baseline:** `39556907c11b8df057a6133ae1cac66ecd7e891e`

## 1. Purpose

Design, implement and test a deterministic, read-only utility that extracts localization key inventories from arbitrary immutable Git tree snapshots and compares source and target inventories. This addresses the key-level automation gap explicitly left unimplemented by TEC-02 v0.4.

The tool is an evidence-generation utility. It is not a translation engine and must not modify localization content.

## 2. Authorized scope — only after approval

Upon approval of this Commission:

1. Inspect the existing repository grammar evidence, scanner, tests and relevant documentation before implementation.
2. Produce a technical design describing accepted input forms, lexical grammar, parsing boundaries, error handling, output schema and deterministic comparison rules.
3. Implement a read-only extractor that reads arbitrary Git tree objects without checking out or modifying the working tree.
4. Preserve, at minimum:
   - localization key spelling and case;
   - version markers such as `:0`;
   - file path and source/target snapshot provenance;
   - duplicate occurrences rather than silently collapsing them;
   - line/occurrence location where deterministically available;
   - raw value boundaries and escaped syntax needed to distinguish records safely.
5. Implement source-to-source and source-to-target comparison with explicit path mapping and deterministic classifications.
6. Define and implement a report schema/validator contract, including required Commission flags and structural constraints.
7. Add isolated fixtures and regression tests for valid records, malformed records, duplicate keys, escaped quotes, comments, multiline values, variables, formatting tags, icon tokens, version markers, path mapping, arbitrary Git trees, missing objects and failure behavior.
8. Document all unsupported syntax and parser limitations. Ambiguous input must fail closed or be classified as unresolved; it must not be silently normalized.

## 3. Required technical design decisions

The design must explicitly specify:

- Whether parsing is line-oriented or stateful across lines and how quoted/multiline values are handled.
- How comments, escaped quotes, duplicate keys and version markers are represented.
- How Git object identity, commit/tree identity, repository provenance and file paths are bound to extracted records.
- How source and target filenames are mapped, including missing and extra files.
- How duplicate keys are reported without losing occurrence identity.
- How malformed or unsupported syntax is surfaced.
- Which comparisons are byte/lexical and which are semantic; semantic translation equivalence is out of scope.
- How deterministic output and stable sorting are guaranteed.
- How report validation differs from factual verification of extracted data.

The implementation must not claim full EU localization grammar coverage unless the supported grammar has been demonstrated by evidence.

## 4. Deliverables

1. Key-level extractor/comparator technical design.
2. Implemented read-only utility and documented invocation interface.
3. Versioned report schema and validator.
4. New isolated test fixtures and regression suite.
5. Test report with exact command, environment, commit SHA, exit codes and results.
6. Threat/failure-mode notes covering malformed data, unavailable Git objects, ambiguous mapping and partial output.
7. Updated TEC-02 procedure and Technical Issue Register, if needed, through the authorized PR.
8. Execution summary mapping implementation and test evidence to TEC-02.

## 5. Acceptance criteria

- **A2-AC-01:** The tool operates on arbitrary immutable Git tree inputs and does not depend on the manifest-pinned working-tree scanner.
- **A2-AC-02:** Source and target records retain commit/tree, repository, path and occurrence provenance.
- **A2-AC-03:** Key spelling, version markers, duplicates and escaped syntax are preserved as specified by the approved grammar.
- **A2-AC-04:** Unsupported or malformed syntax is reported deterministically; no silent data loss or false success.
- **A2-AC-05:** File mapping and key-level classifications are deterministic and documented.
- **A2-AC-06:** Schema validation is reproducible, and its structural limits are distinguished from semantic correctness.
- **A2-AC-07:** Regression tests cover the required positive, negative and boundary cases.
- **A2-AC-08:** Tests are run at an exact recorded commit and evidence is retained.
- **A2-AC-09:** The utility does not edit source/target Git trees, localization files, manifests or production data.
- **A2-AC-10:** No translation correctness or semantic equivalence claim is made by key-presence comparison alone.
- **A2-AC-11:** Project Owner receives a traceable implementation/evidence package and retains final criterion disposition authority.

## 6. Explicit exclusions

- Editing, translating, renaming, deleting or reformatting localization `.yml` files.
- Bulk translation, terminology production, glossary import or approval.
- Changing the pinned source manifest, source commit/tree baseline or historical evidence.
- Modifying the game executable, parser, engine or third-party dependencies outside the approved repository scope.
- Game integration, UI/in-game validation, release, publication or distribution.
- Automatically repairing malformed localization records.
- Inferring translation quality or semantic equivalence from key-level comparison.
- Final Workstream A acceptance or ORA disposition changes.

## 7. Repository and change controls

Implementation must occur on a dedicated branch from a verified `main` baseline and be submitted through a documentation-and-tooling-scoped pull request. No direct change to `main`. New fixtures/tests must be isolated and must not overwrite historical fixtures or evidence. Any need to alter existing production data, source baselines or excluded files is a stop condition requiring separate Project Owner authorization.

## 8. Authorization boundary

**Current status: APPROVED — COMMISSIONED.**

No code, helper script, schema validator, fixture or regression test is authorized for implementation by this draft. No inventory or source/target comparison is authorized under A2 before explicit Project Owner approval.

A2 approval would authorize only the tooling scope stated above. It would not itself authorize a production inventory run under A1, localization edits, release, or final Workstream A acceptance.

---

**End of Approved Commission**


## 9. Project Owner approval and execution controls

**Decision:** APPROVED — COMMISSIONED by the Project Owner on 2027-01-01.

This approval authorizes the design, implementation and isolated testing scope in this Commission. Work must proceed on a dedicated branch and through a scoped pull request; no direct changes to `main`. Any expansion into localization content, source baselines, production data, runtime/game integration or excluded areas requires a separate Project Owner decision. Completion of A2 does not itself establish TEC-02 PASS or final Workstream A acceptance.
