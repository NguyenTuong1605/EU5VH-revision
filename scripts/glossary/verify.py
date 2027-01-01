#!/usr/bin/env python3
"""Independent verification for the Glossary Evidence Pass 2 pipeline.

This verifier does not import or call build_concordance.py or render_docs.py.
It reads the pinned source commit and independently reproduces candidate rows.
"""
from __future__ import annotations

import collections
import csv
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import tarfile
import tempfile
from concurrent.futures import ProcessPoolExecutor

csv.field_size_limit(10**8)
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
OUT = ROOT / "documentation/glossary"
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
from occurrence_stats import duplicate_statistics
MANIFEST_PATH = "documentation/technical-integrity/EU5_V1.4.10_SOURCE_MANIFEST.json"
EXPECTED_SOURCE_REV = "f00d85d3c54c3f138d0034020319c7b53dc58815"
EXPECTED_SOURCE_TREE = "e773aec22190b5e53a95ce136fb4d01e1f630e1b"
EXPECTED_FILE_COUNT = 584
EXPECTED_ANNOTATION_COUNT = 741
EXPECTED_SENSE_COUNT = 87
FIXTURE_MODE = False
WORKERS = 8


class VerificationError(RuntimeError):
    pass


def git(*args, check=True):
    proc = subprocess.run(
        ["git", *args], cwd=ROOT, capture_output=True, check=False
    )
    if check and proc.returncode != 0:
        raise VerificationError(
            f"git {' '.join(args)} failed: "
            + proc.stderr.decode("utf-8", "replace").strip()
        )
    return proc


def load_source_manifest(manifest_path=None):
    manifest_path = manifest_path or (ROOT / MANIFEST_PATH)
    local = pathlib.Path(manifest_path)
    if local.is_file():
        raw = local.read_bytes()
    else:
        proc = git("show", "origin/main:" + MANIFEST_PATH)
        raw = proc.stdout
    try:
        manifest = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise VerificationError("Source manifest is not valid UTF-8 JSON") from exc
    expected = {
        "manifest_id": "EU5VH-SOURCE-MANIFEST-001",
        "source_commit": EXPECTED_SOURCE_REV,
        "source_tree_sha": EXPECTED_SOURCE_TREE,
        "source_root": "source/",
        "file_count": EXPECTED_FILE_COUNT,
    }
    mismatches = {
        key: {"expected": value, "actual": manifest.get(key)}
        for key, value in expected.items()
        if manifest.get(key) != value
    }
    if mismatches:
        raise VerificationError(f"source manifest mismatch: {mismatches}")
    rows = manifest.get("files")
    if not isinstance(rows, list):
        raise VerificationError("source manifest files inventory is missing")
    by_path = {}
    for row in rows:
        path = row.get("path")
        if not isinstance(path, str) or path in by_path:
            raise VerificationError(f"invalid or duplicate manifest path: {path}")
        by_path[path] = row
    if len(by_path) != manifest["file_count"]:
        raise VerificationError("manifest file count disagrees with inventory")
    return manifest, by_path


def verify_source_snapshot(manifest, manifest_rows):
    commit = git("cat-file", "-e", EXPECTED_SOURCE_REV + "^{commit}", check=False)
    if commit.returncode != 0:
        raise VerificationError(
            f"source commit unavailable: {EXPECTED_SOURCE_REV}"
        )
    tree = git("rev-parse", EXPECTED_SOURCE_REV + "^{tree}").stdout.decode(
        "ascii"
    ).strip()
    if tree != EXPECTED_SOURCE_TREE:
        raise VerificationError(
            f"source tree mismatch: expected={EXPECTED_SOURCE_TREE} actual={tree}"
        )

    ls = git(
        "ls-tree", "-r", "-z", "--full-tree", EXPECTED_SOURCE_REV, "--", "source"
    ).stdout
    git_files = {}
    for record in ls.split(b"\0"):
        if not record:
            continue
        meta, path = record.split(b"\t", 1)
        _mode, kind, blob = meta.split(b" ", 2)
        p = path.decode("utf-8")
        if kind == b"blob" and p.startswith("source/") and p.endswith(".yml"):
            git_files[p] = blob.decode("ascii")

    missing = sorted(set(manifest_rows) - set(git_files))
    extra = sorted(set(git_files) - set(manifest_rows))
    if missing or extra:
        raise VerificationError(
            f"source inventory mismatch: missing={missing}, extra={extra}"
        )
    if len(git_files) != manifest["file_count"]:
        raise VerificationError(
            f"source file count mismatch: "
            f"expected={manifest['file_count']} actual={len(git_files)}"
        )

    file_sha256 = {}
    for path, blob in sorted(git_files.items()):
        row = manifest_rows[path]
        if row.get("git_blob_sha1") != blob:
            raise VerificationError(
                f"git blob SHA-1 mismatch: {path}: "
                f"manifest={row.get('git_blob_sha1')} commit={blob}"
            )
        proc = git("show", EXPECTED_SOURCE_REV + ":" + path)
        data = proc.stdout
        if len(data) != row.get("size_bytes"):
            raise VerificationError(f"source byte size mismatch: {path}")
        file_sha256[path] = hashlib.sha256(data).hexdigest()

        if (ROOT / path).is_file():
            working = (ROOT / path).read_bytes()
            if working != data:
                raise VerificationError(
                    f"source working tree differs from pinned snapshot: {path}"
                )
    return git_files, file_sha256


LINE_RE = re.compile(r'^\s*([^\s#:][^:]*):\d*\s*"(.*)"')
BRACKET_RE = re.compile(r"\[([^\[\]]*)\]")
MARKUP_RE = re.compile(r"@\w+!|#[A-Za-z_!]+")
DOLLAR_RE = re.compile(r"\$([^$\s]+)\$")
CONCEPT_PIPE_RE = re.compile(r"^\s*(\w+)\s*\|[^|]*$")
CONCEPT_FN_RE = re.compile(r"Concept\(\s*'(\w+)'")

# Independent copy of the published candidate signal rules. This list mirrors
# build_concordance.py by specification, but is not imported or called by it.
TERMS = {
    "Country": (r"countr(?:y|ies)", r"countr(?:y|ies)(?:_s)?"),
    "State": (r"states?", r"states?"),
    "Nation": (r"nations?", r"nations?"),
    "Ruler": (r"rulers?", r"rulers?(?:_s)?"),
    "Monarch": (r"monarchs?", r"monarchs?"),
    "Monarchy": (r"monarch(?:y|ies)", r"monarch(?:y|ies)"),
    "King": (r"kings?", r"kings?"),
    "Subject": (r"subjects?", r"(?:(?:dis)?loyal_|non_sovereign_)?subjects?"),
    "Vassal": (r"vassals?", r"vassals?"),
    "Tributary": (r"tributar(?:y|ies)", r"tributar(?:y|ies)"),
    "Overlord": (r"overlords?", r"(?:direct_)?overlords?"),
    "Personal Union": (r"personal unions?", r"personal_unions?"),
    "Annexation": (r"annex(?:ation|ations|ed|ing|es)?", r"annex(?:ation|ations|ed|ing)?"),
    "Integration": (r"integrat(?:e|ed|es|ing|ion|ions)", r"integrat(?:e|ed|ing|ion|ion_status)"),
    "Location": (r"locations?", r"locations?(?:_with_icon)?"),
    "Province": (r"provinces?", r"provinces?"),
    "Area": (r"areas?", r"areas?"),
    "Region": (r"regions?", r"regions?"),
    "Pop": (r"pops?", r"pops?"),
    "Population": (r"populations?", r"(?:total_)?population"),
    "Pop Type / Social Class": (r"pop types?|social class(?:es)?", r"pop_types?"),
    "Estate": (r"estates?", r"estates?"),
    "Nobility": (r"nobility", r"nobility"),
    "Noble": (r"nobles?", r"nobles?"),
    "Clergy": (r"clergy", r"clergy"),
    "Cleric": (r"clerics?", r"clerics?"),
    "Burghers": (r"burghers?", r"burghers?"),
    "Commoners": (r"commoners?", r"commoners?"),
    "Peasants": (r"peasants?", r"peasants?"),
    "Levy": (r"lev(?:y|ies|ied|ying)", r"(?:army_|navy_)?lev(?:y|ies)"),
    "Regiment": (r"regiments?", r"(?:regular_|private_)?regiments?"),
    "Standing Army": (r"standing arm(?:y|ies)", r"standing_arm(?:y|ies)"),
    "Regular Army": (r"regular (?:army|armies|regiments?)", r"regular_(?:army|regiments?)"),
    "Stability": (r"stability", r"stability(?:_i|_investment)?"),
    "Legitimacy": (r"legitimacy", r"legitimacy(?:_i)?"),
    "Prestige": (r"prestige", r"prestige(?:_i)?"),
    "Opinion": (r"opinions?", r"(?:(?:diplomatic|cultural|religious|estate)_)?opinions?(?:_i)?"),
    "Trust": (r"trust(?:ed|s)?", r"trust(?:ed|_i|_equilibrium)?"),
    "Authority": (r"authorit(?:y|ies)", r"(?:\w+_)?authority"),
    "Power": (r"powers?", r"(?:\w+_)?powers?"),
    "Control": (r"control(?:s|led|ling)?", r"(?:max_|self_)?control(?:led|s|_i)?"),
    "Proximity": (r"proximity", r"proximity"),
    "Faith": (r"faiths?", r"faith"),
    "Religion": (r"religions?", r"(?:\w+_)?religions?"),
    "Industry": (r"industr(?:y|ies)", r"industr(?:y|ies)"),
    "Core": (r"cores?|cored", r"cores?|cored"),
}
INDEPENDENT_VISIBLE = {
    term: re.compile(r"(?<![A-Za-z])(?:%s)(?![A-Za-z])" % visible_re, re.I)
    for term, (visible_re, _link_re) in TERMS.items()
}
_COMBINED_VISIBLE_PARTS = []
_COMBINED_VISIBLE_MAP = {}
for _index, (_term, (_visible_re, _link_re)) in enumerate(TERMS.items()):
    _group = f"T{_index}"
    _COMBINED_VISIBLE_MAP[_group] = _term
    _COMBINED_VISIBLE_PARTS.append(
        rf"(?P<{_group}>(?<![A-Za-z])(?:{_visible_re})(?![A-Za-z]))"
    )
INDEPENDENT_COMBINED_VISIBLE = re.compile(
    "|".join(_COMBINED_VISIBLE_PARTS), re.I
)
INDEPENDENT_LINK = {
    term: re.compile(r"(?:%s)\Z" % link_re, re.I)
    for term, (_visible_re, link_re) in TERMS.items()
}
DISPLAY_RE = re.compile(
    r"(?:Show|Get)(SubjectType|EstateType|Estate|PopType|GovernmentType)Name\w*\(\s*'(\w+)'"
)


def parse_source(data, source_file):
    occurrences = []
    bad = []
    for line_no, line in enumerate(data.decode("utf-8-sig").splitlines(), 1):
        match = LINE_RE.match(line)
        if match:
            first_quote = line.find('"')
            occurrences.append({
                "source_file": source_file,
                "source_line": line_no,
                "localization_key": match.group(1),
                "raw_value": match.group(2),
                "raw_lexeme": line[first_quote:] if first_quote >= 0 else match.group(2),
            })
        elif line.strip() and not line.strip().startswith("#") and not line.strip().startswith("l_english:"):
            bad.append((line_no, line.strip()[:120]))
    return occurrences, bad


def independent_matches(value):
    hits = collections.defaultdict(list)
    links = []
    brackets = BRACKET_RE.findall(value)
    for bracket in brackets:
        pipe = CONCEPT_PIPE_RE.match(bracket)
        if pipe:
            links.append(("concept_link", pipe.group(1)))
        links.extend(("concept_link", name) for name in CONCEPT_FN_RE.findall(bracket))
    dollars = DOLLAR_RE.findall(value)
    for dollar in dollars:
        base = dollar.split("|")[0]
        if base.startswith("game_concept_"):
            links.append(
                ("variable_ref", re.sub(r"(_desc)$", "", base[len("game_concept_"):]))
            )

    plain = value
    for _ in range(3):
        plain = BRACKET_RE.sub(" ", plain)
    plain = MARKUP_RE.sub(" ", DOLLAR_RE.sub(" ", plain))

    for term in TERMS:
        for match in INDEPENDENT_VISIBLE[term].finditer(plain):
            hits[term].append(("visible_word", match.group(0)))
        for kind, name in links:
            if INDEPENDENT_LINK[term].match(name):
                hits[term].append((kind, name))

    display_terms = {
        ("SubjectType", "vassal"): "Vassal",
        ("SubjectType", "tributary"): "Tributary",
        ("PopType", "nobles"): "Noble",
        ("PopType", "clergy"): "Cleric",
        ("PopType", "burghers"): "Burghers",
        ("PopType", "peasants"): "Peasants",
        ("Estate", "nobles_estate"): "Nobility",
        ("Estate", "clergy_estate"): "Clergy",
        ("Estate", "burghers_estate"): "Burghers",
        ("Estate", "peasants_estate"): "Commoners",
        ("EstateType", "nobles_estate"): "Nobility",
        ("EstateType", "clergy_estate"): "Clergy",
        ("EstateType", "burghers_estate"): "Burghers",
        ("EstateType", "peasants_estate"): "Commoners",
        ("GovernmentType", "monarchy"): "Monarchy",
    }
    for bracket in brackets:
        for kind, name in DISPLAY_RE.findall(bracket):
            term = display_terms.get((kind, name))
            if term:
                hits[term].append(("display_function", name))
    return hits


def read_tsv(name):
    path = HERE / name
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(
            (line for line in handle if not line.startswith("#")),
            delimiter="\t",
            quoting=csv.QUOTE_NONE,
        ))


def recompute_source_candidates(git_files, source_archive_root=None):
    occurrences = []
    bad_lines = []
    key_files = collections.defaultdict(set)
    key_counts = collections.Counter()
    candidate_rows = set()
    entries_matched = set()
    annotations = read_tsv("annotations.tsv")
    exact_annotations = collections.defaultdict(list)
    for row in annotations:
        exact_annotations[
            (row["source_file"], int(row["source_line"]), row["key"])
        ].append(row["term"])
    for path in sorted(git_files):
        if source_archive_root is None:
            data = git("show", EXPECTED_SOURCE_REV + ":" + path).stdout
        else:
            data = (source_archive_root / path).read_bytes()
        parsed, bad = parse_source(data, path)
        bad_lines.extend((path, line, text) for line, text in bad)
        for occ in parsed:
            occurrences.append(occ)
            key = occ["localization_key"]
            key_counts[key] += 1
            key_files[key].add(path)
            hits = independent_matches(occ["raw_value"])
            for term in exact_annotations[
                (path, occ["source_line"], key)
            ]:
                if term not in hits:
                    hits[term] = [("key_context", key)]
            if not hits:
                continue
            entries_matched.add((path, occ["source_line"], key))
            for term in sorted(hits):
                candidate_rows.add((
                    term,
                    path,
                    occ["source_line"],
                    key,
                    occ["raw_value"],
                    "|".join(sorted({hit[0] for hit in hits[term]})),
                    "|".join(sorted({hit[1] for hit in hits[term]})),
                ))
    duplicate_stats = duplicate_statistics(occurrences)
    return {
        "occurrences": occurrences,
        "bad_lines": bad_lines,
        "candidate_rows": candidate_rows,
        "intra_duplicate_keys": duplicate_stats["duplicate_keys_intra_file"],
        "cross_duplicate_keys": duplicate_stats["duplicate_keys_cross_file"],
        "duplicate_occurrences": duplicate_stats["duplicate_occurrences"],
        "entries_matched": len(entries_matched),
    }


def _parallel_recompute_chunk(args):
    chunk, source_archive_root = args
    return recompute_source_candidates(
        dict(chunk), pathlib.Path(source_archive_root)
    )


def recompute_source_candidates_parallel(git_files, source_archive_root, workers=8):
    items = sorted(git_files.items())
    chunk_size = (len(items) + workers - 1) // workers
    chunks = [
        items[index:index + chunk_size]
        for index in range(0, len(items), chunk_size)
    ]
    work = [(chunk, str(source_archive_root)) for chunk in chunks]
    with ProcessPoolExecutor(max_workers=workers) as executor:
        results = list(executor.map(_parallel_recompute_chunk, work))

    occurrences = []
    bad_lines = []
    candidate_rows = set()
    key_counts = collections.Counter()
    key_files = collections.defaultdict(set)
    local_counts = collections.Counter()
    entries_matched = 0
    for result in results:
        occurrences.extend(result["occurrences"])
        bad_lines.extend(result["bad_lines"])
        candidate_rows.update(result["candidate_rows"])
        entries_matched += result["entries_matched"]
    duplicate_stats = duplicate_statistics(occurrences)
    return {
        "occurrences": occurrences,
 "bad_lines": bad_lines,
        "candidate_rows": candidate_rows,
        "intra_duplicate_keys": duplicate_stats["duplicate_keys_intra_file"],
        "cross_duplicate_keys": duplicate_stats["duplicate_keys_cross_file"],
        "duplicate_occurrences": duplicate_stats["duplicate_occurrences"],
        "entries_matched": entries_matched,
    }


def verify_annotations(recomputed):
    annotations = read_tsv("annotations.tsv")
    senses = read_tsv("senses.tsv")
    if len(annotations) != EXPECTED_ANNOTATION_COUNT:
        raise VerificationError(
            f"annotation count changed: "
            f"expected={EXPECTED_ANNOTATION_COUNT} actual={len(annotations)}"
        )
    if len(senses) != EXPECTED_SENSE_COUNT:
        raise VerificationError(
            f"sense count changed: "
            f"expected={EXPECTED_SENSE_COUNT} actual={len(senses)}"
        )
    sense_keys = {(row["term"], row["sense_id"]) for row in senses}
    occurrence_index = collections.defaultdict(list)
    for occurrence in recomputed["occurrences"]:
        occurrence_index[
            (
                occurrence["source_file"],
                occurrence["source_line"],
                occurrence["localization_key"],
            )
        ].append(occurrence)
    seen = set()
    for row in annotations:
        required = {
            "term", "key", "source_file", "source_line",
            "sense_id", "evidence_type", "confidence", "note",
        }
        missing = sorted(required - set(row))
        if missing:
            raise VerificationError(
                f"annotation missing occurrence/schema fields: {missing}"
            )
        identity = (
            row["term"],
            row["source_file"],
            int(row["source_line"]),
            row["key"],
        )
        if identity in seen:
            raise VerificationError(
                f"duplicate annotation occurrence ID: {identity}"
            )
        seen.add(identity)
        if (row["term"], row["sense_id"]) not in sense_keys:
            raise VerificationError(
                f"annotation references unknown sense: "
                f"{row['term']}/{row['sense_id']}"
            )
        matches = occurrence_index[
            (
                row["source_file"],
                int(row["source_line"]),
                row["key"],
            )
        ]
        if len(matches) != 1:
            raise VerificationError(
                f"annotation does not identify exactly one occurrence: "
                f"{identity}, matches={len(matches)}"
            )
    return annotations, senses


def verify_csv_and_stats(recomputed, file_sha256, source_archive_root=None):
    stats = json.loads((HERE / "stats.json").read_text(encoding="utf-8"))
    if stats.get("source_rev") != EXPECTED_SOURCE_REV:
        raise VerificationError(
            f"stats source_rev mismatch: expected={EXPECTED_SOURCE_REV} "
            f"actual={stats.get('source_rev')}"
        )

    manifest_path = HERE / "source_manifest.csv"
    manifest_rows = list(csv.DictReader(
        manifest_path.open(encoding="utf-8", newline="")
    ))
    manifest_by_path = {row["source_file"]: row for row in manifest_rows}
    if len(manifest_by_path) != len(manifest_rows):
        raise VerificationError("duplicate source_manifest.csv path")
    if set(manifest_by_path) != set(file_sha256):
        missing = sorted(set(file_sha256) - set(manifest_by_path))
        extra = sorted(set(manifest_by_path) - set(file_sha256))
        raise VerificationError(
            f"source_manifest.csv inventory mismatch: missing={missing}, extra={extra}"
        )
    for path, sha256 in file_sha256.items():
        row = manifest_by_path[path]
        if row["sha256"] != sha256:
            raise VerificationError(
                f"source_manifest.csv SHA-256 mismatch: {path}: "
                f"manifest={row['sha256']} bytes={sha256}"
            )
        if row["status"] != "OK":
            raise VerificationError(f"source_manifest.csv status not OK: {path}")

    csv_path = OUT / "GLOSSARY_CONCORDANCE.csv"
    raw = csv_path.read_bytes()
    if len(raw) != stats.get("csv_bytes"):
        raise VerificationError(
            f"CSV byte size mismatch: stats={stats.get('csv_bytes')} actual={len(raw)}"
        )
    csv_sha = hashlib.sha256(raw).hexdigest()
    if csv_sha != stats.get("csv_sha256"):
        raise VerificationError(
            f"CSV SHA-256 mismatch: stats={stats.get('csv_sha256')} actual={csv_sha}"
        )

    independent = recomputed["candidate_rows"]
    csv_rows = []
    csv_by_identity = {}
    csv_multiplicity = collections.Counter()
    source_line_cache = {}
    with csv_path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        required = {
            "term", "term_scope", "source_file", "source_line",
            "localization_key", "english_text", "match_types",
            "matched_forms", "review_status",
        }
        if reader.fieldnames is None or not required.issubset(reader.fieldnames):
            raise VerificationError("CSV header missing required columns")
        for row in reader:
            line_no = int(row["source_line"])
            identity = (
                row["source_file"],
                line_no,
                row["localization_key"],
                row["term"],
            )
            if identity in csv_by_identity:
                raise VerificationError(
                    f"duplicate occurrence candidate ID in CSV: {identity}"
                )
            csv_by_identity[identity] = row
            csv_multiplicity[
                (row["source_file"], line_no, row["localization_key"])
            ] += 1

            if row["source_file"] not in source_line_cache:
                if source_archive_root is None:
                    line_text = git(
                        "show", EXPECTED_SOURCE_REV + ":" + row["source_file"]
                    ).stdout.decode("utf-8-sig").splitlines()
                else:
                    line_text = (
                        source_archive_root / row["source_file"]
                    ).read_text(encoding="utf-8-sig").splitlines()
                source_line_cache[row["source_file"]] = line_text
            try:
                line = source_line_cache[row["source_file"]][line_no - 1]
            except (UnicodeDecodeError, IndexError):
                raise VerificationError(
                    f"invalid CSV source line: {row['source_file']}:{line_no}"
                )
            line_match = LINE_RE.match(line)
            if not line_match or line_match.group(1) != row["localization_key"]:
                raise VerificationError(
                    f"CSV key/line mismatch: "
                    f"{row['source_file']}:{line_no}:{row['localization_key']}"
                )
            if line_match.group(2) != row["english_text"]:
                raise VerificationError(
                    f"CSV raw text mismatch: "
                    f"{row['source_file']}:{line_no}:{row['localization_key']}"
                )

            candidate = (
                row["term"],
                row["source_file"],
                line_no,
                row["localization_key"],
                row["english_text"],
                row["match_types"],
                row["matched_forms"],
            )
            csv_rows.append(candidate)

    candidate_set = set(tuple(row) for row in csv_rows)
    missing_candidates = sorted(independent - candidate_set)
    extra_candidates = sorted(candidate_set - independent)
    if missing_candidates:
        raise VerificationError(
            f"missing candidate rows={len(missing_candidates)} "
            f"first={missing_candidates[:5]}"
        )
    if extra_candidates:
        raise VerificationError(
            f"extra candidate rows={len(extra_candidates)} "
            f"first={extra_candidates[:5]}"
        )

    if stats.get("rows") != len(csv_rows):
        raise VerificationError(
            f"stats rows mismatch: stats={stats.get('rows')} actual={len(csv_rows)}"
        )
    if stats.get("entries_total") != len(recomputed["occurrences"]):
        raise VerificationError(
            f"stats entries_total mismatch: "
            f"stats={stats.get('entries_total')} "
            f"actual={len(recomputed['occurrences'])}"
        )
    if stats.get("duplicate_keys_intra_file") != recomputed["intra_duplicate_keys"]:
        raise VerificationError(
            f"stats intra-file duplicate mismatch: "
            f"stats={stats.get('duplicate_keys_intra_file')} "
            f"actual={recomputed['intra_duplicate_keys']}"
        )
    if stats.get("duplicate_keys_cross_file") != recomputed["cross_duplicate_keys"]:
        raise VerificationError(
            f"stats cross-file duplicate mismatch: "
            f"stats={stats.get('duplicate_keys_cross_file')} "
            f"actual={recomputed['cross_duplicate_keys']}"
        )
    if stats.get("duplicate_occurrences") != recomputed["duplicate_occurrences"]:
        raise VerificationError(
            f"stats duplicate occurrences mismatch: "
            f"stats={stats.get('duplicate_occurrences')} "
            f"actual={recomputed['duplicate_occurrences']}"
        )
    return {
        "rows": len(csv_rows),
        "missing_candidates": len(missing_candidates),
        "extra_candidates": len(extra_candidates),
        "candidate_set_size": len(independent),
        "csv_sha256": csv_sha,
    }


GENERATED_MARKDOWN = (
    "GLOSSARY_CONCORDANCE.md",
    "GLOSSARY_EVIDENCE_REPORT.md",
    "GLOSSARY_REVIEW_RECOMMENDATIONS.md",
    "GLOSSARY_SEMANTIC_MODEL.md",
)


def verify_generated_markdown(stats):
    for name in GENERATED_MARKDOWN:
        path = OUT / name
        if not path.is_file():
            raise VerificationError(f"generated Markdown artifact missing: {name}")
        text = path.read_text(encoding="utf-8")
        if not text.strip():
            raise VerificationError(f"generated Markdown artifact empty: {name}")
        if "a14427c2652454f8aa5394ec22aa91163ed1184b" in text:
            raise VerificationError(
                f"stale source revision in generated Markdown: {name}"
            )
        if stats.get("source_rev") not in text:
            raise VerificationError(
                f"pinned source revision missing from generated Markdown: {name}"
            )

    required_aggregates = {
        "584": str(stats.get("files_total")),
        "253404": str(stats.get("entries_total")),
        "40439": str(stats.get("rows")),
        "741": str(stats.get("annotations_total")),
        "630": str(stats.get("rows_independent_review_needed")),
    }
    if not FIXTURE_MODE:
        pass
    concordance = (OUT / "GLOSSARY_CONCORDANCE.md").read_text(
        encoding="utf-8"
    )
    report = (OUT / "GLOSSARY_EVIDENCE_REPORT.md").read_text(
        encoding="utf-8"
    )
    combined = concordance + "\n" + report
    if FIXTURE_MODE:
        fixture_expected = (
            f"Files: {stats['files_total']}",
            f"Entries: {stats['entries_total']}",
            f"Rows: {stats['rows']}",
            f"Reviewed: {stats['rows_reviewed']}",
            f"Annotations: {stats['annotations_total']}",
            f"CSV SHA-256: {stats['csv_sha256']}",
        )
        missing = [value for value in fixture_expected if value not in combined]
        if missing:
            raise VerificationError(
                f"generated Markdown aggregate mismatch, missing={missing}"
            )
        return {
            "artifacts": list(GENERATED_MARKDOWN),
            "required_count": len(GENERATED_MARKDOWN),
        }
    expected_strings = (
        stats["source_rev"],
        str(stats["files_total"]),
        str(stats["entries_total"]),
        f"{stats['entries_total']:,}".replace(",", "."),
        str(stats["rows"]),
        f"{stats['rows']:,}".replace(",", "."),
        str(stats["rows_reviewed"]),
        f"{stats['rows_reviewed']:,}".replace(",", "."),
        str(stats["annotations_total"]),
        str(stats["rows_independent_review_needed"]),
        stats["csv_sha256"],
    )
    missing = [value for value in expected_strings if value not in combined]
    if missing:
        raise VerificationError(
            f"generated Markdown aggregate mismatch, missing={missing}"
        )
    return {
        "artifacts": list(GENERATED_MARKDOWN),
        "required_count": len(GENERATED_MARKDOWN),
    }


def verify():
    manifest, manifest_rows = load_source_manifest()
    git_files, file_sha256 = verify_source_snapshot(manifest, manifest_rows)
    with tempfile.TemporaryDirectory(prefix="eu5vh-glossary-verify-") as td:
        archive_root = pathlib.Path(td)
        archive = git("archive", "--format=tar", EXPECTED_SOURCE_REV, "--", "source")
        with tarfile.open(fileobj=__import__("io").BytesIO(archive.stdout), mode="r:") as tar:
            tar.extractall(archive_root)
        recomputed = recompute_source_candidates_parallel(
            git_files, archive_root, workers=WORKERS
        )
        annotations, senses = verify_annotations(recomputed)
        csv_report = verify_csv_and_stats(
            recomputed, file_sha256, source_archive_root=archive_root
        )

    stats = json.loads((HERE / "stats.json").read_text(encoding="utf-8"))
    markdown_report = verify_generated_markdown(stats)
    if stats.get("annotations_total") != len(annotations):
        raise VerificationError(
            f"stats annotations_total mismatch: "
            f"stats={stats.get('annotations_total')} actual={len(annotations)}"
        )
    if stats.get("senses_defined") != len(senses):
        raise VerificationError(
            f"stats senses_defined mismatch: "
            f"stats={stats.get('senses_defined')} actual={len(senses)}"
        )
    print(
        "OK:"
        f" source_commit={EXPECTED_SOURCE_REV}"
        f" source_tree={EXPECTED_SOURCE_TREE}"
        f" files={len(git_files)}"
        f" entries={len(recomputed['occurrences'])}"
        f" candidate_rows={csv_report['rows']}"
        f" missing_candidates={csv_report['missing_candidates']}"
        f" extra_candidates={csv_report['extra_candidates']}"
        f" annotations={len(annotations)}"
        f" duplicate_intra={recomputed['intra_duplicate_keys']}"
        f" duplicate_cross={recomputed['cross_duplicate_keys']}"
        f" duplicate_occurrences={recomputed['duplicate_occurrences']}"
        f" generated_markdown={markdown_report['required_count']}"
    )
    return 0


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=pathlib.Path)
    parser.add_argument("--manifest-path", type=pathlib.Path)
    parser.add_argument("--source-rev")
    parser.add_argument("--source-tree")
    parser.add_argument("--source-file-count", type=int)
    parser.add_argument("--annotation-count", type=int)
    parser.add_argument("--sense-count", type=int)
    parser.add_argument("--fixture-mode", action="store_true")
    parser.add_argument("--workers", type=int, default=8)
    args = parser.parse_args()

    if args.repo_root:
        ROOT = args.repo_root.resolve()
        HERE = ROOT / "scripts/glossary"
        OUT = ROOT / "documentation/glossary"
    if args.manifest_path:
        MANIFEST_PATH = str(
            args.manifest_path.resolve()
        )
    if args.source_rev:
        EXPECTED_SOURCE_REV = args.source_rev
    if args.source_tree:
        EXPECTED_SOURCE_TREE = args.source_tree
    if args.source_file_count:
        EXPECTED_FILE_COUNT = args.source_file_count
    if args.annotation_count is not None:
        EXPECTED_ANNOTATION_COUNT = args.annotation_count
    if args.sense_count is not None:
        EXPECTED_SENSE_COUNT = args.sense_count
    FIXTURE_MODE = args.fixture_mode
    WORKERS = args.workers

    try:
        raise SystemExit(verify())
    except VerificationError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
