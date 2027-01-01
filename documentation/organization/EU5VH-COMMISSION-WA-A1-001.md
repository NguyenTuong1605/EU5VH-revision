# EU5VH-COMMISSION-WA-A1-001 — TEC-02 File-level Inventory Execution

- **Commission ID:** EU5VH-COMMISSION-WA-A1-001
- **Version:** 0.1
- **Status:** APPROVED — COMMISSIONED
- **Date prepared:** 2027-01-01
- **Commission authority:** Project Owner
- **Parent Commission:** EU5VH-COMMISSION-ORA-CORRECTION-001 v0.1
- **Workstream:** A — Technical Readiness
- **Criterion:** TEC-02 (file-level inventory evidence)
- **Repository:** `NguyenTuong1605/EU5VH-revision`
- **Procedure:** `EU5VH-TEC-02 v0.4`
- **Procedure baseline:** merge commit `39556907c11b8df057a6133ae1cac66ecd7e891e`

## 1. Purpose

Execute the file-level Git inventory procedure specified in TEC-02 v0.4 against explicitly approved immutable source and target snapshots. Produce a traceable report and evidence package sufficient for review of the file-level portion of TEC-02.

This Commission addresses file-level inventory only. It does not implement key-level extraction or comparison.

## 2. Preconditions — execution must not begin until satisfied

Before any inventory command is run, the Project Owner must approve or explicitly confirm in the execution record:

1. `OLD_SOURCE_REF`: full immutable commit SHA for the previous source snapshot.
2. `NEW_SOURCE_REF`: full immutable commit SHA for the new source snapshot.
3. `TARGET_REF`: full immutable commit SHA for the target localization snapshot.
4. Source and target repository URLs, repository roots, and the path-mapping rule.
5. The execution mode: `single_object_database` or `separate_repositories`.
6. The dedicated output directory and evidence-retention location.

Each snapshot must be resolved to and recorded with its commit SHA and tree SHA. Moving branch names, an uncommitted working tree, or an unverified copied directory are not acceptable snapshot identities. If any input, root, mapping, or repository provenance is ambiguous, stop and request a Project Owner decision.

## 3. Authorized scope

Upon approval of this Commission and satisfaction of the preconditions:

- Follow the exact file-level inventory procedure in TEC-02 v0.4.
- Use only the documented Git inventory operations and the approved snapshot identities.
- Record repository provenance, roots, path mapping, commands, exit codes, stdout/stderr and generated artifacts.
- Produce old-source, new-source and target file inventories, source path/object diffs, and a report conforming structurally to the TEC-02 v0.4 report contract.
- Validate one concrete report instance against the documented JSON Schema using an already available, suitable validator. If no suitable validator is available, record the blocker; do not create new validator code under this Commission.
- Perform semantic checks beyond JSON Schema where required by TEC-02 v0.4, including path uniqueness, count-to-record arithmetic, blob/path provenance and truth of classifications.
- Record failures and partial results without converting them to zero counts or successful results.

The procedure is read-only with respect to the source and target Git trees. It may fetch missing Git objects only as permitted by the selected execution mode and must record that provenance. It writes outputs only to a new dedicated output directory and must refuse to reuse an existing directory.

## 4. Deliverables

1. Approved input/snapshot identity record.
2. Exact execution transcript with command, exit code, stdout and stderr.
3. Generated inventory artifacts and cryptographic hashes.
4. TEC-02 v0.4 JSON report instance.
5. Structural schema-validation result, or documented validator availability blocker.
6. Semantic consistency-check record.
7. File-level execution report mapping each result to TEC-02.
8. Updated Technical Issue Register entries, if findings warrant changes.

## 5. Acceptance criteria

- **A1-AC-01:** All three snapshots have approved immutable commit and tree identities.
- **A1-AC-02:** Repository execution mode and provenance are explicit and internally consistent.
- **A1-AC-03:** Commands are executed only in repositories whose object databases contain the referenced commits.
- **A1-AC-04:** Output artifacts are written to a new dedicated directory; no source/target Git tree is modified.
- **A1-AC-05:** Transcript records exact commands, exit codes and output references.
- **A1-AC-06:** A concrete report instance is structurally validated, or the inability to validate is documented without claiming PASS.
- **A1-AC-07:** Semantic checks address the deliberate schema limitations identified in TEC-02 v0.4.
- **A1-AC-08:** Findings, limitations and deviations are traceable; no key-level claims are inferred from file-level data.
- **A1-AC-09:** No localization file, source file, manifest, fixture, test, script or production artifact is modified.
- **A1-AC-10:** Results are submitted for Project Owner review; the executor does not self-dispose TEC-02.

## 6. Explicit exclusions

- No key-level extraction, comparison, duplicate-key detection or key-drift classification.
- No new executable utility, validator, script or regression test.
- No localization `.yml` edits, translation, terminology approval or production work.
- No source manifest, pinned source baseline or historical evidence changes.
- No game integration, runtime/UI test, release, publication or distribution.
- No residual-risk acceptance or ORA disposition change.
- No use of the historical pinned scanner as a substitute for this inventory execution.

## 7. Evidence and reporting controls

The report must distinguish command execution, schema validation and semantic verification as separate evidence layers. A schema-valid report is not proof that the underlying inventory is factually correct. Failed commands, missing commits, ambiguous mapping and incomplete artifacts must remain visible as unresolved outcomes.

The execution report must identify the exact repository HEAD used for the procedure, but the approved source/target snapshot identities remain the actual comparison inputs.

## 8. Authorization boundary

**Current status: APPROVED — COMMISSIONED.**

No inventory command, fetch for this Commission, report generation or snapshot comparison is authorized by this draft. Execution begins only after explicit Project Owner approval of this Commission and its required input identities.

Approval of A1 does not authorize key-level tooling, source/localization edits, release work, or final Workstream A acceptance.

---

**End of Approved Commission**


## 9. Project Owner approval and execution gate

**Decision:** APPROVED — COMMISSIONED by the Project Owner on 2027-01-01.

This approval authorizes the A1 scope in this document, but does not authorize inventory execution until all six preconditions in Section 2 are explicitly approved or confirmed in the execution record. In particular, no snapshot comparison or inventory command may begin before the three immutable refs, repository roots/URLs, path mapping, execution mode, output directory and evidence-retention location are approved. These inputs remain **PENDING**. Approval of this Commission is not approval of TEC-02 criterion closure.
