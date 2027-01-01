# EU5VH-TEC-02 — Key-level Inventory Tooling Design

- **Document ID:** EU5VH-TEC-02-KEY-INVENTORY-DESIGN
- **Version:** 0.1
- **Status:** DRAFT — IMPLEMENTATION BASELINE
- **Commission:** EU5VH-COMMISSION-WA-A2-001 v0.1
- **Design baseline:** f63d01396509b0e0a678cbb28c4c616cefa80549
- **Date:** 2027-01-01

## 1. Purpose and non-goals

Specify a deterministic, read-only extractor and comparator for EU5 localization records in arbitrary immutable Git trees. The tool produces auditable key-occurrence inventories and deterministic source-to-source / source-to-target drift reports.

It is not a game parser, YAML parser, translation validator, semantic-equivalence checker, translation engine or repair utility. A key-presence match does not prove translation correctness or in-game rendering.

## 2. Repository inspection findings

The existing tests/scan_grammar_evidence_v0_1.py is tied to the manifest-pinned source/ working tree. It validates the pinned source manifest and performs a physical-line lexical survey. Its classify_key_line recognizes key spellings and optional numeric version markers, but scan_file does not preserve full occurrence identity or extract arbitrary Git-tree snapshots. It must remain unchanged and must not be repurposed as the new extractor.

The existing correction suite imports that scanner and corpus validator. The corpus validator checks fixture/corpus structure and explicitly distinguishes TOOL_BEHAVIOR_TEST: NOT_RUN; it is not a substitute for tests of the new utility. No pyproject.toml or requirements.txt exists at the inspected repository root, so the implementation should use only the Python standard library and the Git executable.

## 3. Proposed architecture

### 3.1 Components

1. **Git tree reader** — resolves a full commit SHA to its tree, enumerates tracked blobs under an explicitly supplied root using NUL-delimited Git output, and reads blob bytes by object ID. It never checks out a commit or reads a mutable working-tree file as snapshot content.
2. **Localization record lexer** — decodes UTF-8 strictly, accepts and records an optional UTF-8 BOM, recognizes the currently evidenced key token alphabet [A-Za-z0-9_.\-']+, preserves key case and optional numeric version marker, and scans quoted values with escape-aware quote termination.
3. **Occurrence model** — records repository identity, commit SHA, tree SHA, root, relative path, key, version marker, occurrence ordinal, start/end physical line, raw quoted value bytes/text and a stable record digest. Duplicate occurrences remain separate records.
4. **Inventory serializer** — emits deterministic UTF-8 JSON with stable ordering and explicit schema/version identifiers.
5. **Comparator** — compares inventories without normalizing key case, version markers, path names or values. It emits occurrence-aware counts and classifications, not inferred semantic translation results.
6. **Report validator** — validates the report structure and separately performs semantic consistency checks (unique occurrence IDs, count arithmetic, valid provenance, mapping coverage and classification truth).

### 3.2 Git object access

The implementation will accept a repository working-directory path and immutable full commit SHA. It must:
- resolve <sha>^{commit} and <sha>^{tree} and record both;
- enumerate only blob entries under the requested root using git ls-tree -r -z --full-tree;
- parse NUL-delimited records so unusual path bytes cannot be confused with line separators;
- read each blob using git cat-file blob <blob-sha>;
- fail closed if the object is missing, the object type is unsupported, the root is absent, or Git returns malformed output;
- avoid checkout, index writes, ref updates, filters and working-tree mutation.

Repository URL/provenance is supplied explicitly by the invocation and is recorded as an assertion by the operator; local Git object data alone cannot authenticate a remote URL.

### 3.3 Supported lexical grammar — initial bounded profile

The initial profile is intentionally narrower than a complete Paradox localization grammar:

- A record begins with a key token, a colon, an optional decimal version marker, optional horizontal whitespace, and an opening double quote.
- Key spelling and case are preserved exactly. Version marker is represented as a string or null; :0 and no marker are distinct.
- A line beginning with a recognized localization language header (for example l_english:) is metadata, not a key record.
- Blank lines and full-line comments outside quoted records are ignored but counted in file metadata.
- Quoted values may continue across physical lines. A quote closes only when preceded by an even-length run of backslashes. Raw content and line range are preserved; no unescaping or normalization is applied.
- Escaped quotes, literal backslash-n sequences, variables, formatting tokens, icon tokens, dollar placeholders and Unicode text remain raw content.
- Duplicate keys are preserved as distinct occurrences, including duplicates within one file and across files.
- A key-like line that does not conform to the record grammar, unterminated quoted value, invalid UTF-8, ambiguous continuation, unsupported record shape or unexpected trailing syntax is an explicit parse error. The extractor must not silently skip or normalize it.

The initial profile does not claim full EU localization grammar coverage. Any syntax found in the corpus or source survey that cannot be represented without ambiguity must be documented as unsupported and handled fail-closed.

### 3.4 Comparison semantics

The comparison model distinguishes two questions:

**Source-to-source drift**
- SOURCE_FILE_ADDED, SOURCE_FILE_REMOVED, SOURCE_FILE_CHANGED;
- SOURCE_KEY_ADDED, SOURCE_KEY_REMOVED;
- SOURCE_VERSION_MARKER_CHANGED;
- occurrence-count increases/decreases per path and key; duplicate occurrences remain separate records and are never collapsed;
- SOURCE_VALUE_CHANGED as a raw lexical change only.

**New-source-to-target coverage**
- TARGET_FILE_MISSING, TARGET_FILE_EXTRA;
- TARGET_KEY_MISSING, TARGET_KEY_EXTRA;
- TARGET_VERSION_MARKER_MISMATCH;
- duplicate occurrences are reported with counts and paths, not collapsed.

Source/target path mapping must be explicit input. No filename equivalence is inferred. The default is no implicit mapping; every source file included in coverage comparison must map to exactly one target path, and target paths must not be assigned to multiple source paths. Unmapped and extra files are reported, not silently paired.

Target values are not compared for semantic equivalence. Raw value digests may be emitted for audit, but differing translated text is not a drift failure by itself. The report must not infer translation quality, semantic equivalence, correctness or parser acceptance.

### 3.5 Determinism

- Sort repository-relative paths by their UTF-8 byte representation.
- Preserve occurrence order within each file.
- Use explicit schema and tool versions.
- Use canonical JSON serialization (UTF-8, sorted object keys, stable arrays, no timestamps inside content-derived identity).
- Separate run metadata (timestamp, operator, invocation) from content-derived inventory identity.
- Derive occurrence identity from commit/tree identity, blob identity, path, line range, key, marker, occurrence ordinal and raw-value digest; never from a mutable array index alone.

## 4. Input and output contracts

The implementation is expected to provide two commands:

1. inventory: repository path, repository URL/provenance label, full commit SHA, root path and output path; emits one immutable snapshot inventory.
2. compare: old-source inventory, new-source inventory, target inventory, explicit path-map JSON and output path; emits a comparison report.

Output files must be created only at caller-specified new paths. Existing output files are refused by default. Source/target Git objects and working trees are never modified.

The schema must require:
- schema ID and tool version;
- repository URL/provenance label, repository root and snapshot commit/tree;
- requested root and enumerated path/object metadata;
- per-file parse status and per-occurrence key, marker, path, line range, raw value representation and digest;
- per-file `parse_status`, `parse_errors`, and `unresolved_records`;
- duplicate occurrence records;
- explicit path-map provenance, including operator-supplied source and `explicit_one_to_one` requirement;
- classifications and count summaries;
- parse errors and unresolved records.

Schema validation and semantic verification are separate. Schema validity alone does not prove Git provenance, correct extraction, unique paths, count arithmetic or truthful classifications.

Report semantic verification must independently check classification truth against the underlying old-source, new-source and target inventories when those inventories are supplied. It must also verify count arithmetic and snapshot totals, mapping coverage, target-file extra/missing classification, classification-row shapes and valid values. Structural-only validation remains insufficient.

## 5. Failure policy

The tool exits non-zero and emits no successful final report when:
- commit/tree resolution fails;
- Git object is unavailable or not a blob;
- path bytes cannot be represented safely in the declared encoding;
- UTF-8 decoding fails;
- a key-like record is malformed or unsupported;
- a quoted value is unterminated or ambiguous;
- path mapping is missing, many-to-one or otherwise invalid;
- input inventory provenance or schema is inconsistent;
- semantic consistency checks fail.

Partial diagnostics may be written to stderr or a separately named failure artifact, but must never be mislabeled as a complete successful inventory.

## 6. Security and scope controls

- Standard-library Python only; invoke Git using argument arrays, never a shell command string.
- No network access, credentials, remote fetch, automatic checkout, submodule traversal or Git ref mutation.
- Repository URL is metadata supplied by the operator, not independently verified.
- No localization .yml, source, manifest, existing fixture or historical evidence modification.
- New code, tests and fixtures are isolated under dedicated tooling/test paths and reviewed through a dedicated PR.
- No game runtime, parser, UI or release claims.

## 7. Open design decisions before implementation completion

1. Confirm whether the first implementation should reject non-UTF-8 Git paths or encode raw path bytes as base64 while also providing a display form.
2. Confirm whether inline trailing comments after a closing quote occur in the supported source corpus; until established, non-whitespace trailing syntax should fail closed.
3. Confirm whether any valid localization record uses a physical multiline quoted value; the lexer will preserve multiline values but tests must distinguish supported behavior from unsupported ambiguity.
4. Establish exact target inventory root and path-map input contract when A1 snapshot inputs are approved. A2 can test with isolated synthetic Git repositories and must not perform the production A1 inventory.

## 8. Design disposition

This is an implementation baseline under A2, not a claim of complete grammar coverage or TEC-02 PASS. Any discovered grammar expansion must be supported by an isolated fixture, documented design change and regression test before it is accepted.
