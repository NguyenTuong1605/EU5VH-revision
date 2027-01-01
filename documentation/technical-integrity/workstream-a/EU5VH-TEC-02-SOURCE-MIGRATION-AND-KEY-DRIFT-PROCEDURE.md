# EU5VH-TEC-02 — Source Migration and Key Drift Procedure

- **Document ID:** EU5VH-TEC-02
- **Version:** 0.1
- **Status:** DRAFT
- **Commission:** EU5VH-COMMISSION-ORA-CORRECTION-001 v0.1
- **Workstream:** A — Technical Readiness
- **Criteria:** TEC-02
- **Owner:** Project Owner
- **Prepared by:** AI Localization Partner
- **Repository baseline tested:** `edc8de61c1ee2120871a1442aed48a4c84aa814e`
- **Source baseline:** EU5 v1.4.10 English source at commit `f00d85d3c54c3f138d0034020319c7b53dc58815`

## 1. Purpose

This procedure defines a read-only, reproducible method for handling source migration and localization key drift. It does not modify source manifests or localization source files.

Repository review found that existing artifacts provide source provenance and manifest verification, but did not define an end-to-end migration/key-drift comparison procedure. This procedure closes that gap.

## 2. Inputs

Required inputs:

- Old source/reference commit.
- New source/reference commit.
- Target localization tree or explicit localization snapshot.
- `documentation/technical-integrity/EU5_V1.4.10_SOURCE_MANIFEST.json`.
- A clean or identified working tree.

No source version may be substituted without recording its commit and tree SHA.

## 3. Reproducibility checks

Verify the pinned source baseline:

```bash
python3 tests/scan_grammar_evidence_v0_1.py
```

Verify repository state:

```bash
git rev-parse HEAD
git status --porcelain=v1
```

The scanner verifies the pinned source commit, source tree SHA, manifest file inventory, byte sizes and Git blob identities for all 584 manifest-listed files.

## 4. Key inventory

For each source snapshot, extract active localized entries by using the same lexical grammar as `tests/scan_grammar_evidence_v0_1.py`:

- UTF-8 BOM is required for each `.yml` source file.
- Normal keys use `KEY: "value"`.
- Version-marker keys use `KEY:N "value"`.
- Normalize the key identity by removing the `:N` version marker.
- Comments and unclassified lines are excluded from the key inventory.

A key inventory must retain:

- normalized key;
- source file;
- raw version marker, if present;
- source value;
- source line;
- source blob SHA-1.

## 5. Source migration comparison

Compare two source snapshots:

1. Record old commit and new commit.
2. Verify each commit resolves to a commit object.
3. Extract inventories for both commits.
4. Classify each normalized key:
   - `ADDED`: present only in the new snapshot;
   - `REMOVED`: present only in the old snapshot;
   - `CHANGED`: present in both but source value or version-marker grammar changed;
   - `UNCHANGED`: identical normalized key and source value.
5. Record duplicate normalized keys separately. Do not infer a winner.
6. Generate a machine-readable report containing old/new commit IDs, inventory counts and the four classifications.
7. Preserve the report; do not overwrite source or manifest files.

The comparison must not infer localization inheritance by itself.

## 6. Localization key-drift handling

For each source key inventory, compare against the target localization inventory:

| Classification | Required disposition |
|---|---|
| Target key missing | Create migration issue; do not translate or rename without Commission |
| Target key added | Report for source-relevance review; do not assume it is valid |
| Target key changed | Compare source value, version marker and context; mark review required |
| Target key unchanged | Record inheritance candidate only |
| Duplicate key | Report collision; do not choose a precedence rule |

The resulting categories are:

- `MISSING_SOURCE_ENTRY`
- `ADDED_LOCALIZATION_ENTRY`
- `CHANGED_SOURCE_VALUE`
- `CHANGED_VERSION_MARKER`
- `UNCHANGED_INHERITANCE_CANDIDATE`
- `DUPLICATE_KEY`

No category grants approval to edit or retain a value.

## 7. Evidence and issue handling

Each migration report must include:

- repository commit SHA;
- source commit SHA and tree SHA;
- old/new source inventory commit IDs;
- target localization snapshot SHA or commit;
- manifest verification result;
- key-count summary;
- added, removed, changed and duplicate lists;
- command used;
- exit code;
- unresolved limitations.

Findings affecting source or target assets must be recorded in a Technical Issue Register and submitted to a separate Commission before production edits.

## 8. Explicit exclusions

This procedure does not:

- modify `.yml` files;
- rename or delete keys;
- change source manifests or source baselines;
- infer Approved translations;
- merge duplicate keys;
- claim source-vs-target semantic equivalence;
- authorize localization production.
