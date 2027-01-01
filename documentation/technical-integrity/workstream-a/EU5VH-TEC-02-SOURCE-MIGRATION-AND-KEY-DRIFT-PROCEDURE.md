# EU5VH-TEC-02 — Source Migration and Key Drift Procedure

- **Document ID:** EU5VH-TEC-02
- **Version:** 0.4
- **Status:** DRAFT — PARTIALLY SPECIFIED; KEY-LEVEL AUTOMATION BLOCKED
- **Commission:** EU5VH-COMMISSION-ORA-CORRECTION-001 v0.1
- **Workstream:** A — Technical Readiness
- **Criteria:** TEC-02
- **Owner:** Project Owner
- **Prepared by:** AI Localization Partner
- **Procedure revision baseline:** Correction Pass from PR #18 HEAD `abc110f588b2fbde76c6b87fbdf368a2a1ea7308`
- **Pinned EU5 source snapshot:** `f00d85d3c54c3f138d0034020319c7b53dc58815`

## 1. Purpose and capability boundary

This procedure is **read-only with respect to the Git source and target snapshots**. It does not modify source, target localization files, manifests, or corpus fixtures. It does create inventory and transcript artifacts in a dedicated output directory in the operator's working filesystem. Those artifacts are outputs of the procedure, not changes to the Git snapshots.

**Important limitation:** the existing `tests/scan_grammar_evidence_v0_1.py` is pinned to the manifest's single source commit and working-tree source root. It verifies that snapshot and performs lexical statistics. It does not accept arbitrary source commits, extract key/value inventories from arbitrary Git trees, or compare source keys with target localization keys. Its `--source-root` option does not remove the manifest pin. Therefore it cannot be represented as an implementation of the key-level migration procedure below.

This revision specifies reproducible Git-level file inventory extraction and a bounded report contract. It does **not** claim that key-level extraction/comparison is implemented. A read-only key-inventory utility and its tests require a separate, explicit Commission before code is added.

## 2. Required inputs and repository execution modes

Record the following before each comparison:

- `OLD_SOURCE_REF`: immutable commit SHA for the previous English source snapshot.
- `NEW_SOURCE_REF`: immutable commit SHA for the new English source snapshot.
- `TARGET_REF`: immutable commit SHA for the target localization snapshot.
- `SOURCE_ROOT`: repository-relative source directory, normally `source`.
- `TARGET_ROOT`: repository-relative target localization directory.
- `REPOSITORY_HEAD`: commit SHA of the repository containing the procedure and evidence.
- `MANIFEST_REF`: commit SHA containing the applicable source manifest, if one is in scope.

Do not use moving branch names as recorded evidence values. Resolve each input to a commit SHA and record the corresponding tree SHA. A local working-tree directory is not an immutable snapshot.

Choose and record exactly one of these execution modes:

1. **Single object database:** all three input commits are available in the object database of the repository where the commands run. If a commit is not present, fetch it into that repository before starting the inventory run, then verify and record the resolved commit and tree SHAs. Fetching changes the local repository's object database and refs, but does not modify the source/target commit trees being inventoried. Record the fetch source and command as provenance.
2. **Separate repositories:** when the source snapshots and target snapshot belong to different repositories and are not all available in one object database, run the applicable inventory commands separately inside each owning repository. Record each repository URL, immutable commit SHA, tree SHA, and root. Preserve the resulting inventory artifacts unchanged, then perform path mapping and comparison on those artifacts. Do not run `git cat-file`, `git ls-tree`, or `git diff` for a commit in a repository whose object database does not contain that commit. Do not treat a copied working directory as a Git snapshot.

The commands in Section 3 implement the single-object-database mode. In separate-repository mode, run the relevant `cat-file` and `ls-tree` inventory operations in each owning repository; source-to-source `git diff` is run only where both source commits exist in the same object database. If they do not, compare the recorded source inventory artifacts instead. The report must state the mode and repository provenance for every snapshot.

## 3. Reproducible Git file-inventory extraction

Run from a clean clone or a dedicated temporary worktree of the repository containing all required commits. The commands are read-only with respect to Git source/target snapshots, but **they write output artifacts to the filesystem**. Set `OUTPUT_DIR` to a new, dedicated path. The guard below fails rather than reusing or overwriting an existing directory. Replace example values with recorded inputs; do not run with unresolved placeholders.

```bash
set -eu

OLD_SOURCE_REF="<full-old-commit-sha>"
NEW_SOURCE_REF="<full-new-commit-sha>"
TARGET_REF="<full-target-commit-sha>"
SOURCE_ROOT="source"
TARGET_ROOT="<confirmed-target-localization-root>"
OUTPUT_DIR="<new-dedicated-output-directory>"

if [ -e "$OUTPUT_DIR" ]; then
  printf 'Refusing to reuse existing output directory: %s\n' "$OUTPUT_DIR" >&2
  exit 1
fi
mkdir "$OUTPUT_DIR"

git cat-file -e "${OLD_SOURCE_REF}^{commit}"
git cat-file -e "${NEW_SOURCE_REF}^{commit}"
git cat-file -e "${TARGET_REF}^{commit}"

printf 'old_commit=%s\n' "$(git rev-parse "${OLD_SOURCE_REF}^{commit}")" > "$OUTPUT_DIR/snapshot-identities.txt"
printf 'old_tree=%s\n' "$(git rev-parse "${OLD_SOURCE_REF}^{tree}")" >> "$OUTPUT_DIR/snapshot-identities.txt"
printf 'new_commit=%s\n' "$(git rev-parse "${NEW_SOURCE_REF}^{commit}")" >> "$OUTPUT_DIR/snapshot-identities.txt"
printf 'new_tree=%s\n' "$(git rev-parse "${NEW_SOURCE_REF}^{tree}")" >> "$OUTPUT_DIR/snapshot-identities.txt"
printf 'target_commit=%s\n' "$(git rev-parse "${TARGET_REF}^{commit}")" >> "$OUTPUT_DIR/snapshot-identities.txt"
printf 'target_tree=%s\n' "$(git rev-parse "${TARGET_REF}^{tree}")" >> "$OUTPUT_DIR/snapshot-identities.txt"

git ls-tree -r -l --full-tree "${OLD_SOURCE_REF}" -- "$SOURCE_ROOT" > "$OUTPUT_DIR/old-source-files.txt"
git ls-tree -r -l --full-tree "${NEW_SOURCE_REF}" -- "$SOURCE_ROOT" > "$OUTPUT_DIR/new-source-files.txt"
git ls-tree -r -l --full-tree "${TARGET_REF}" -- "$TARGET_ROOT" > "$OUTPUT_DIR/target-localization-files.txt"

git diff --name-status --no-renames "${OLD_SOURCE_REF}" "${NEW_SOURCE_REF}" -- "$SOURCE_ROOT" > "$OUTPUT_DIR/source-file-path-diff.txt"
git diff --raw --no-abbrev --no-renames "${OLD_SOURCE_REF}" "${NEW_SOURCE_REF}" -- "$SOURCE_ROOT" > "$OUTPUT_DIR/source-file-object-diff.txt"
```

Interpretation:

- Each `ls-tree -r -l` record identifies a tracked tree entry with mode, object type, blob object ID, byte size and path.
- `source-file-path-diff.txt` records added, deleted and modified paths between source snapshots.
- `source-file-object-diff.txt` records old/new Git object identities for changed paths.
- All generated artifacts are written only beneath the newly created `OUTPUT_DIR`; no output is written into the repository root or an unspecified pre-existing path.
- Preserve the exact command transcript, exit codes, input SHAs, repository provenance and output files together.
- An empty diff means no tracked path/content change under the selected root; it does not establish key-level equivalence.
- Git path output is a file-level inventory only. Do not infer key additions, removals, version-marker changes, duplicate keys, or translation correctness from path-level results.

For the pinned v1.4.10 baseline only, the existing manifest check may additionally be run:

```bash
python3 tests/scan_grammar_evidence_v0_1.py
```

This verifies the pinned manifest/source snapshot against the repository working tree. It is not a substitute for the old/new/target comparison above.

### 3.1 Execution evidence distinction — 2027-01-01

The Execution Verification published in PR #18 at repository HEAD `81cf1c005be87372d7b39770c54dc9d650b5ad69` includes a successful run of the pinned grammar scanner and verification of 584/584 manifest paths, sizes and Git blob identities. That run validates the pinned source-manifest/scanner layer only.

It does **not** execute the Git file-inventory extraction commands in this section, produce the old/new/target inventory artifacts, or validate the file-level report schema. Accordingly, file-level procedure execution remains **NOT EXECUTED / NOT VERIFIED**. The scanner result must not be used to close this evidence gap.

## 4. File-level classification

Compare records by repository-relative path and Git blob identity, using the path-mapping rule declared for the run:

| Classification | Deterministic condition |
|---|---|
| `FILE_ADDED` | Path exists in the new source inventory but not the old source inventory |
| `FILE_REMOVED` | Path exists in the old source inventory but not the new source inventory |
| `FILE_CONTENT_CHANGED` | Path exists in both inventories but blob object IDs differ |
| `FILE_UNCHANGED` | Path exists in both inventories and blob object IDs match |
| `TARGET_FILE_MISSING` | A source path selected for localization has no corresponding target path under the declared path-mapping rule |
| `TARGET_FILE_EXTRA` | A target path has no corresponding source path under the declared path-mapping rule |

The path-mapping rule must be stated in each report. If source and target naming conventions differ, mapping must be supplied and reviewed; this procedure does not invent filename equivalence.

## 5. Key-level inventory and drift — NOT YET EXECUTABLE

A complete key-level comparison requires a deterministic extractor that can read arbitrary Git tree objects without changing the working tree, apply a documented EU localization lexical grammar, preserve version markers and duplicate occurrences, and compare source and target inventories. The existing scanner does not provide those capabilities.

Until a separately commissioned utility and tests exist:

- Do not report `KEY_ADDED`, `KEY_REMOVED`, `KEY_VALUE_CHANGED`, `VERSION_MARKER_CHANGED`, `DUPLICATE_KEY`, or `TARGET_KEY_MISSING` as verified classifications.
- Do not infer key-level drift from file-level Git diffs.
- Mark key-level status `NOT_EXECUTED — TOOLING NOT AVAILABLE`.
- Record this as an unresolved TEC-02 gap and seek a separate Commission for a read-only extractor, comparison utility, schema validation and regression tests.

This explicit stop condition prevents a manual or unverified process from being presented as reproducible automation.

## 6. Report contract (JSON Schema)

The following schema defines the report contract for the specified **file-level** comparison. It requires the key-level Commission flag and applies structural conditions between each classification and its blob fields. It deliberately does not claim to validate the correctness of the underlying comparison.

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "urn:eu5vh:schemas:tec-02-file-inventory-report:0.4",
  "title": "EU5VH TEC-02 File Inventory Comparison Report",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "report_id", "repository", "repository_head", "execution_mode", "inputs",
    "path_mapping_rule", "file_inventory", "key_inventory",
    "commands", "limitations"
  ],
  "properties": {
    "report_id": { "type": "string", "minLength": 1 },
    "repository": { "type": "string", "minLength": 1 },
    "repository_head": { "$ref": "#/$defs/sha" },
    "execution_mode": { "enum": ["single_object_database", "separate_repositories"] },
    "inputs": {
      "type": "object",
      "additionalProperties": false,
      "required": ["old_source", "new_source", "target"],
      "properties": {
        "old_source": { "$ref": "#/$defs/snapshot" },
        "new_source": { "$ref": "#/$defs/snapshot" },
        "target": { "$ref": "#/$defs/snapshot" },
        "manifest_ref": { "anyOf": [{ "$ref": "#/$defs/sha" }, { "type": "null" }] }
      }
    },
    "path_mapping_rule": { "type": "string", "minLength": 1 },
    "file_inventory": {
      "type": "object",
      "additionalProperties": false,
      "required": ["old_count", "new_count", "target_count", "classifications"],
      "properties": {
        "old_count": { "type": "integer", "minimum": 0 },
        "new_count": { "type": "integer", "minimum": 0 },
        "target_count": { "type": "integer", "minimum": 0 },
        "classifications": {
          "type": "array",
          "items": {
            "type": "object",
            "additionalProperties": false,
            "required": ["classification", "path", "old_blob", "new_blob", "target_blob"],
            "properties": {
              "classification": {
                "enum": [
                  "FILE_ADDED", "FILE_REMOVED", "FILE_CONTENT_CHANGED",
                  "FILE_UNCHANGED", "TARGET_FILE_MISSING", "TARGET_FILE_EXTRA"
                ]
              },
              "path": { "type": "string", "minLength": 1 },
              "old_blob": { "anyOf": [{ "$ref": "#/$defs/sha" }, { "type": "null" }] },
              "new_blob": { "anyOf": [{ "$ref": "#/$defs/sha" }, { "type": "null" }] },
              "target_blob": { "anyOf": [{ "$ref": "#/$defs/sha" }, { "type": "null" }] }
            },
            "allOf": [
              {
                "if": { "properties": { "classification": { "const": "FILE_ADDED" } }, "required": ["classification"] },
                "then": { "properties": { "old_blob": { "type": "null" }, "new_blob": { "$ref": "#/$defs/sha" } } }
              },
              {
                "if": { "properties": { "classification": { "const": "FILE_REMOVED" } }, "required": ["classification"] },
                "then": { "properties": { "old_blob": { "$ref": "#/$defs/sha" }, "new_blob": { "type": "null" } } }
              },
              {
                "if": { "properties": { "classification": { "const": "FILE_CONTENT_CHANGED" } }, "required": ["classification"] },
                "then": { "properties": { "old_blob": { "$ref": "#/$defs/sha" }, "new_blob": { "$ref": "#/$defs/sha" } } }
              },
              {
                "if": { "properties": { "classification": { "const": "FILE_UNCHANGED" } }, "required": ["classification"] },
                "then": { "properties": { "old_blob": { "$ref": "#/$defs/sha" }, "new_blob": { "$ref": "#/$defs/sha" } } }
              },
              {
                "if": { "properties": { "classification": { "const": "TARGET_FILE_MISSING" } }, "required": ["classification"] },
                "then": { "properties": { "target_blob": { "type": "null" } } }
              },
              {
                "if": { "properties": { "classification": { "const": "TARGET_FILE_EXTRA" } }, "required": ["classification"] },
                "then": { "properties": { "target_blob": { "$ref": "#/$defs/sha" } } }
              }
            ]
          }
        }
      }
    },
    "key_inventory": {
      "type": "object",
      "additionalProperties": false,
      "required": ["status", "reason", "separate_commission_required"],
      "properties": {
        "status": { "const": "NOT_EXECUTED — TOOLING NOT AVAILABLE" },
        "reason": { "type": "string", "minLength": 1 },
        "separate_commission_required": { "type": "boolean", "const": true }
      }
    },
    "commands": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["command", "exit_code"],
        "properties": {
          "command": { "type": "string", "minLength": 1 },
          "exit_code": { "type": "integer" },
          "stdout_artifact": { "type": ["string", "null"] },
          "stderr_artifact": { "type": ["string", "null"] }
        }
      }
    },
    "limitations": { "type": "array", "items": { "type": "string" } }
  },
  "$defs": {
    "sha": { "type": "string", "pattern": "^[0-9a-f]{40}$" },
    "snapshot": {
      "type": "object",
      "additionalProperties": false,
      "required": ["repository_url", "commit", "tree", "root"],
      "properties": {
        "repository_url": { "type": "string", "minLength": 1 },
        "commit": { "$ref": "#/$defs/sha" },
        "tree": { "$ref": "#/$defs/sha" },
        "root": { "type": "string", "minLength": 1 }
      }
    }
  }
}
```

### 6.1 Deliberate schema limits

The schema enforces required fields, SHA formats, allowed classifications, null/non-null blob-field shape for each classification, and the explicit separate-Commission flag. It does **not** establish that the supplied blob identities actually belong to the stated commits or paths. Nor does standard JSON Schema in this contract establish cross-record path uniqueness, count-to-record arithmetic, or equality/inequality of two blob values. Those are semantic and evidence checks that the report producer or a separately specified validator must perform.

A schema-valid report is therefore structurally conformant only. It is not proof that inventory extraction ran correctly, that source and target paths were mapped correctly, or that a classification is factually true.

## 7. Evidence, failures and issue handling

For each run, preserve:

- execution mode and repository URL for each snapshot;
- exact repository HEAD and old/new/target commit and tree SHAs;
- selected roots and path-mapping rule;
- manifest identity and verification result, where applicable;
- exact commands, exit codes, stdout/stderr and generated artifacts;
- file inventory counts and classifications;
- key-inventory status and reason;
- unresolved issues, assumptions and limitations.

Stop the comparison on an invalid commit, missing root, failed command, ambiguous path mapping, or incomplete output. Do not convert a failed or partial extraction into a zero-count result. Record defects in the Technical Issue Register. Any source/target edit or automated key-level implementation requires separate authorization.

## 8. Explicit exclusions

This procedure does not:

- modify localization `.yml` files, source files, source manifests or source snapshots;
- modify corpus fixtures or historical test evidence;
- rename/delete keys, resolve duplicates, or select precedence rules;
- approve translations or infer semantic equivalence;
- authorize bulk translation, production edits, integration, release, publication or distribution;
- accept residual risk or change ORA dispositions.

## 9. TEC-02 completion status

**File-level inventory:** procedure specified with reproducible Git commands, explicit repository execution modes, isolated output artifacts, and a bounded machine-readable report contract. The separate pinned scanner execution passed, but it did not execute these inventory commands; procedure execution evidence remains pending.

**Key-level migration and localization drift:** NOT IMPLEMENTED and NOT VALIDATED. A separate Commission is required before adding the missing read-only utility and tests.

Accordingly, this document is a controlled partial response to TEC-02, not evidence that the full TEC-02 criterion has passed.
