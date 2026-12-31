#!/usr/bin/env python3
"""EU5VH Glossary Evidence Pass 2 - build the concordance (DRAFT - NOT APPROVED).

Run from the repository root:
    python3 -I scripts/glossary/build_concordance.py
Reads source files from the pinned git commit (not the working tree), merges the
hand-written judgements in senses.tsv / annotations.tsv, and writes the CSV,
the manifest and the statistics file. Deterministic: same commit, same output.
"""
import collections, csv, gzip, hashlib, io, json, pathlib, re, subprocess, sys

SOURCE_REV = "f00d85d3c54c3f138d0034020319c7b53dc58815"
VI_DIR = "Europa Universalis V Viet hoa"
HERE = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path("documentation/glossary")

# term -> (scope, visible-text regex, concept-link / $game_concept_*$ name regex)
TERMS = {
 "Country": ("glossary", r"countr(?:y|ies)", r"countr(?:y|ies)(?:_s)?"),
 "State": ("glossary", r"states?", r"states?"),
 "Nation": ("related", r"nations?", r"nations?"),
 "Ruler": ("glossary", r"rulers?", r"rulers?(?:_s)?"),
 "Monarch": ("glossary", r"monarchs?", r"monarchs?"),
 "Monarchy": ("glossary", r"monarch(?:y|ies)", r"monarch(?:y|ies)"),
 "King": ("related", r"kings?", r"kings?"),
 "Subject": ("glossary", r"subjects?", r"(?:(?:dis)?loyal_|non_sovereign_)?subjects?"),
 "Vassal": ("glossary", r"vassals?", r"vassals?"),
 "Tributary": ("glossary", r"tributar(?:y|ies)", r"tributar(?:y|ies)"),
 "Overlord": ("related", r"overlords?", r"(?:direct_)?overlords?"),
 "Personal Union": ("glossary", r"personal unions?", r"personal_unions?"),
 "Annexation": ("glossary", r"annex(?:ation|ations|ed|ing|es)?", r"annex(?:ation|ations|ed|ing)?"),
 "Integration": ("glossary", r"integrat(?:e|ed|es|ing|ion|ions)", r"integrat(?:e|ed|ing|ion|ion_status)"),
 "Location": ("glossary", r"locations?", r"locations?(?:_with_icon)?"),
 "Province": ("glossary", r"provinces?", r"provinces?"),
 "Area": ("glossary", r"areas?", r"areas?"),
 "Region": ("glossary", r"regions?", r"regions?"),
 "Pop": ("glossary", r"pops?", r"pops?"),
 "Population": ("glossary", r"populations?", r"(?:total_)?population"),
 "Pop Type / Social Class": ("related", r"pop types?|social class(?:es)?", r"pop_types?"),
 "Estate": ("glossary", r"estates?", r"estates?"),
 "Nobility": ("glossary", r"nobility", r"nobility"),
 "Noble": ("related", r"nobles?", r"nobles?"),
 "Clergy": ("glossary", r"clergy", r"clergy"),
 "Cleric": ("related", r"clerics?", r"clerics?"),
 "Burghers": ("glossary", r"burghers?", r"burghers?"),
 "Commoners": ("glossary", r"commoners?", r"commoners?"),
 "Peasants": ("glossary", r"peasants?", r"peasants?"),
 "Levy": ("glossary", r"lev(?:y|ies|ied|ying)", r"(?:army_|navy_)?lev(?:y|ies)"),
 "Regiment": ("glossary", r"regiments?", r"(?:regular_|private_)?regiments?"),
 "Standing Army": ("glossary", r"standing arm(?:y|ies)", r"standing_arm(?:y|ies)"),
 "Regular Army": ("related", r"regular (?:army|armies|regiments?)", r"regular_(?:army|regiments?)"),
 "Stability": ("glossary", r"stability", r"stability(?:_i|_investment)?"),
 "Legitimacy": ("glossary", r"legitimacy", r"legitimacy(?:_i)?"),
 "Prestige": ("glossary", r"prestige", r"prestige(?:_i)?"),
 "Opinion": ("glossary", r"opinions?", r"(?:(?:diplomatic|cultural|religious|estate)_)?opinions?(?:_i)?"),
 "Trust": ("related", r"trust(?:ed|s)?", r"trust(?:ed|_i|_equilibrium)?"),
 "Authority": ("glossary", r"authorit(?:y|ies)", r"(?:\w+_)?authority"),
 "Power": ("glossary", r"powers?", r"(?:\w+_)?powers?"),
 "Control": ("glossary", r"control(?:s|led|ling)?", r"(?:max_|self_)?control(?:led|s|_i)?"),
 "Proximity": ("glossary", r"proximity", r"proximity"),
 "Faith": ("glossary", r"faiths?", r"faith"),
 "Religion": ("related", r"religions?", r"(?:\w+_)?religions?"),
 "Industry": ("glossary", r"industr(?:y|ies)", r"industr(?:y|ies)"),
 "Core": ("glossary", r"cores?|cored", r"cores?|cored"),
}
VIS = {t: re.compile(r"(?<![A-Za-z])(?:%s)(?![A-Za-z])" % v[1], re.I) for t, v in TERMS.items()}
LINK = {t: re.compile(r"(?:%s)\Z" % v[2], re.I) for t, v in TERMS.items()}

LINE = re.compile(r'^\s*([^\s#:][^:]*):\d*\s*"(.*)"')
BRACKET = re.compile(r"\[([^\[\]]*)\]")
CONCEPT_PIPE = re.compile(r"^\s*(\w+)\s*\|[^|]*$")
CONCEPT_FN = re.compile(r"Concept\(\s*'(\w+)'")
DOLLAR = re.compile(r"\$([^$\s]+)\$")
# Data functions that render a term's in-game label, e.g. [ShowSubjectTypeName('vassal')].
DISPLAY = re.compile(r"(?:Show|Get)(SubjectType|EstateType|Estate|PopType|GovernmentType)Name\w*\(\s*'(\w+)'")
DISPLAY_TERMS = {("SubjectType", "vassal"): "Vassal", ("SubjectType", "tributary"): "Tributary",
    ("PopType", "nobles"): "Noble", ("PopType", "clergy"): "Cleric", ("PopType", "burghers"): "Burghers",
    ("PopType", "peasants"): "Peasants", ("GovernmentType", "monarchy"): "Monarchy"}
for _kind in ("Estate", "EstateType"):
    DISPLAY_TERMS.update({(_kind, "nobles_estate"): "Nobility", (_kind, "clergy_estate"): "Clergy",
        (_kind, "burghers_estate"): "Burghers", (_kind, "peasants_estate"): "Commoners"})
MARKUP = re.compile(r"@\w+!|#[A-Za-z_!]+")

# File-name based domain. This is Contextual Evidence only, never a meaning claim.
DOMAINS = [
 ("Tôn giáo", r"religio|church|cathol|pope|papa|islam|buddh|hindu|reformation|heres|saint|god|holy|cardinal"),
 ("Quân sự", r"combat|army|arm(y|ies)_|unit|war(_|s_)|military|navy|naval|siege|general|casus|mercenar|regiment|levy|levies|battle"),
 ("Ngoại giao và quan hệ quốc gia", r"diplom|subject|country_interaction|international_org|union|peace|treat|hre|empire|relation|rival|alliance|wargoal"),
 ("Kinh tế và thương mại", r"econom|trade|market|goods|building|production|food|loan|bank|coloni"),
 ("Xã hội và đẳng cấp", r"estate|pops?_|societ|cultur|language|dynast|character|marriage"),
 ("Địa lý và lãnh thổ", r"location|province|area|region|climate|terrain|topograph|vegetation|continent|map|explor|expedition"),
 ("Chính trị và chính quyền", r"government|law|reform|polic|cabinet|parliament|govern|privilege|bureaucra|formable|integration|core|situation|disaster"),
 ("Giao diện và hệ thống chung", r"interface|gui|tooltip|alert|message|hint|tutorial|setting|menu|frontend|outliner|notification|concept|trigger|effect|modifier|common|debug|achievement|credits|mapmode|game_rule|loading"),
]
def domain_of(path):
    rel = path[len("source/"):].lower()
    name = rel.rsplit("/", 1)[-1]
    if rel.startswith("location_names/"):
        return "Địa lý và lãnh thổ"
    for key in (name, rel):
        for label, pat in DOMAINS:
            if re.search(pat, key):
                return label
    return "Khác / Chưa xác định"

def git(*args):
    return subprocess.run(["git", *args], capture_output=True, check=True).stdout

MANIFEST_PATH = "documentation/technical-integrity/EU5_V1.4.10_SOURCE_MANIFEST.json"

def load_source_manifest():
    local = pathlib.Path(MANIFEST_PATH)
    if local.is_file():
        raw = local.read_bytes()
    else:
        try:
            raw = git("show", "origin/main:" + MANIFEST_PATH)
        except subprocess.CalledProcessError as exc:
            raise RuntimeError(
                "Required source manifest is unavailable: "
                f"{MANIFEST_PATH}. Fetch/checkout origin/main or add the committed manifest."
            ) from exc
    try:
        manifest = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise RuntimeError("Source manifest is not valid UTF-8 JSON") from exc
    required = {
        "manifest_id": "EU5VH-SOURCE-MANIFEST-001",
        "source_commit": SOURCE_REV,
        "source_tree_sha": "e773aec22190b5e53a95ce136fb4d01e1f630e1b",
        "source_root": "source/",
        "file_count": 584,
    }
    mismatches = {
        k: {"expected": value, "actual": manifest.get(k)}
        for k, value in required.items()
        if manifest.get(k) != value
    }
    if mismatches:
        raise RuntimeError(f"Source manifest mismatch: {mismatches}")
    rows = manifest.get("files")
    if not isinstance(rows, list):
        raise RuntimeError("Source manifest has no file inventory")
    return manifest, {r["path"]: r for r in rows}

def verify_source_manifest(manifest, manifest_rows):
    subprocess.run(
        ["git", "cat-file", "-e", SOURCE_REV + "^{commit}"],
        capture_output=True,
        check=True,
    )
    tree = git("rev-parse", SOURCE_REV + "^{tree}").decode("ascii").strip()
    if tree != manifest["source_tree_sha"]:
        raise RuntimeError(
            f"Source tree mismatch: expected {manifest['source_tree_sha']}, got {tree}"
        )
    listed = subprocess.run(
        ["git", "ls-tree", "-r", "-z", "--full-tree", SOURCE_REV, "--", "source"],
        capture_output=True,
        check=True,
    ).stdout
    git_files = {}
    for record in listed.split(b"\0"):
        if not record:
            continue
        meta, path = record.split(b"\t", 1)
        mode, kind, blob = meta.split(b" ", 2)
        p = path.decode("utf-8")
        if kind == b"blob" and p.startswith("source/") and p.endswith(".yml"):
            git_files[p] = blob.decode("ascii")
    if set(git_files) != set(manifest_rows):
        missing = sorted(set(manifest_rows) - set(git_files))
        extra = sorted(set(git_files) - set(manifest_rows))
        raise RuntimeError(
            f"Source inventory mismatch: missing={missing}, extra={extra}"
        )
    if len(git_files) != manifest["file_count"]:
        raise RuntimeError(
            f"Source file count mismatch: expected {manifest['file_count']}, got {len(git_files)}"
        )
    for path, blob in sorted(git_files.items()):
        row = manifest_rows[path]
        if row.get("git_blob_sha1") != blob:
            raise RuntimeError(
                f"Git blob SHA-1 mismatch: {path}: manifest={row.get('git_blob_sha1')} commit={blob}"
            )
        data = git("show", SOURCE_REV + ":" + path)
        if len(data) != row.get("size_bytes"):
            raise RuntimeError(f"Source byte size mismatch: {path}")

def parse(data, source_file=""):
    """Preserve every declaration as an independent occurrence."""
    occurrences, bad = [], []
    for no, line in enumerate(data.decode("utf-8-sig").splitlines(), 1):
        m = LINE.match(line)
        if m:
            first_quote = line.find('"')
            raw_lexeme = line[first_quote:] if first_quote >= 0 else m.group(2)
            occurrences.append({
                "source_file": source_file,
                "source_line": no,
                "localization_key": m.group(1),
                "raw_value": m.group(2),
                "raw_lexeme": raw_lexeme,
            })
        else:
            s = line.strip()
            if s and not s.startswith("#") and not s.startswith("l_english:"):
                bad.append((no, s[:120]))
    return occurrences, bad

def match(value):
    """Return {term: [(match_type, form)]} plus the variables present."""
    brackets = BRACKET.findall(value)
    dollars = DOLLAR.findall(value)
    links = []
    for b in brackets:
        m = CONCEPT_PIPE.match(b)
        if m:
            links.append(("concept_link", m.group(1)))
        links += [("concept_link", n) for n in CONCEPT_FN.findall(b)]
    for d in dollars:
        d = d.split("|")[0]
        if d.startswith("game_concept_"):
            links.append(("variable_ref", re.sub(r"(_desc)$", "", d[13:])))
    plain = value
    for _ in range(3):
        plain = BRACKET.sub(" ", plain)
    plain = MARKUP.sub(" ", DOLLAR.sub(" ", plain))
    hits = collections.defaultdict(list)
    for term in TERMS:
        for m in VIS[term].finditer(plain):
            hits[term].append(("visible_word", m.group(0)))
        for kind, name in links:
            if LINK[term].match(name):
                hits[term].append((kind, name))
    for b in brackets:
        for kind, name in DISPLAY.findall(b):
            if (kind, name) in DISPLAY_TERMS:
                hits[DISPLAY_TERMS[kind, name]].append(("display_function", name))
    variables = ["[%s]" % b for b in brackets] + ["$%s$" % d for d in dollars]
    return hits, variables

def tsv(name):
    p = HERE / name
    if not p.exists():
        return []
    with p.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader((l for l in f if not l.startswith("#")), delimiter="\t", quoting=csv.QUOTE_NONE))

# Renderings to look for in the existing Vietnamese text of entries where the English word is visible.
# Co-occurrence only (no word alignment): a hit does not prove the word translates the term.
VI_CHECK = {
 "State": ["nhà nước", "quốc gia", "tiểu bang", "trạng thái"], "Subject": ["chủ thể", "chư hầu", "thần dân", "đối tượng", "chủ đề", "phụ thuộc"],
 "Vassal": ["chư hầu"], "Tributary": ["chư hầu", "nhánh sông", "cống nạp"], "Overlord": ["lãnh chúa", "chúa tể", "bá chủ", "tông chủ"],
 "Annexation": ["sáp nhập", "phụ lục"], "Integration": ["hợp nhất", "tích hợp", "hội nhập", "sáp nhập"],
 "Location": ["địa điểm", "vị trí", "khu vực"], "Area": ["khu vực", "vùng", "lĩnh vực"], "Region": ["vùng", "khu vực"],
 "Estate": ["đẳng cấp", "điền trang", "bất động sản", "tầng lớp"], "Levy": ["thuế", "trưng binh", "trưng tập", "nghĩa vụ"],
 "Legitimacy": ["chính danh", "hợp pháp", "chính thống", "chính đáng"], "Opinion": ["ý kiến", "quan điểm", "thiện cảm"],
 "Authority": ["quyền lực", "thẩm quyền", "quyền uy", "chính quyền"], "Power": ["quyền lực", "sức mạnh", "cường quốc", "nguồn điện"],
 "Faith": ["đức tin", "tín ngưỡng", "niềm tin", "tôn giáo"], "Core": ["cốt lõi", "lõi"], "Pop": ["pop", "nhạc pop", "dân số", "dân cư"],
 "Ruler": ["người cai trị", "thước"], "Clergy": ["giáo sĩ", "tăng lữ"]}

def main():
    manifest_spec, manifest_rows = load_source_manifest()
    verify_source_manifest(manifest_spec, manifest_rows)
    files = sorted(f for f in git("ls-tree", "-r", "-z", "--name-only", SOURCE_REV, "--", "source").decode().split("\0") if f.endswith(".yml"))
    vi_files = set(git("ls-tree", "-r", "-z", "--name-only", SOURCE_REV, "--", VI_DIR).decode().split("\0"))
    sense_rows = tsv("senses.tsv")
    annotation_rows = tsv("annotations.tsv")
    senses = {(r["term"], r["sense_id"]): r for r in sense_rows}
    notes = {}
    for r in annotation_rows:
        required = {"term", "key", "source_file", "source_line"}
        missing = sorted(required - set(r))
        if missing:
            raise RuntimeError(f"Annotation row is missing occurrence identity fields: {missing}")
        k = (r["term"], r["source_file"], int(r["source_line"]), r["key"])
        if k in notes:
            raise RuntimeError(f"Duplicate annotation occurrence identity: {k}")
        assert (r["term"], r["sense_id"]) in senses, "unknown sense %s" % r
        notes[k] = r
    fields = ["term", "term_scope", "source_file", "source_line", "localization_key", "english_text", "vietnamese_reference",
              "match_types", "matched_forms", "variables", "domain", "review_status", "sense_id", "concept",
              "relation_note", "vietnamese_proposal", "evidence_type", "confidence", "limitation_note"]
    manifest, rows, used = [], [], set()
    stats = {t: {"rows": 0, "reviewed": 0, "visible": 0, "files": set(), "domains": collections.Counter(),
                 "senses": collections.Counter(), "confidence": collections.Counter(),
                 "evidence": collections.Counter(), "independent_review_needed": 0,
                 "high_confidence_direct": 0} for t in TERMS}
    total_entries, entries_hit, unparsed, failed = 0, 0, [], []
    all_keys = collections.Counter()
    intra_duplicate_keys = set()
    cross_file_duplicate_keys = set()
    duplicate_occurrences = 0
    key_files = collections.defaultdict(set)
    key_occurrences = collections.defaultdict(list)
    for f in files:
        data = git("show", "%s:%s" % (SOURCE_REV, f))
        try:
            occurrences, bad = parse(data, f)
        except UnicodeDecodeError as e:
            failed.append([f, str(e)]); manifest.append([f, hashlib.sha256(data).hexdigest(), 0, 0, "FAILED"]); continue
        unparsed += [[f, n, s] for n, s in bad]
        vi_path = VI_DIR + "/" + f[len("source/"):]
        vi_occurrences = parse(git("show", "%s:%s" % (SOURCE_REV, vi_path)), vi_path)[0] if vi_path in vi_files else []
        vi_by_key = collections.defaultdict(list)
        for occ in vi_occurrences:
            vi_by_key[occ["localization_key"]].append(occ)
        total_entries += len(occurrences)
        n_hit = 0
        local_key_counts = collections.Counter(o["localization_key"] for o in occurrences)
        for key, count in local_key_counts.items():
            if count > 1:
                intra_duplicate_keys.add(key)
            all_keys[key] += count
            key_files[key].add(f)
        for occ in occurrences:
            key = occ["localization_key"]
            no = occ["source_line"]
            value = occ["raw_value"]
            key_occurrences[key].append(occ)
            hits, variables = match(value)
            # an annotation may also attach a term to an entry that the patterns miss
            for (t, sf, sl, k) in notes:
                if sf == f and sl == no and k == key and t not in hits:
                    hits[t] = [("key_context", key)]
            if not hits:
                continue
            n_hit += 1; entries_hit += 1
            vi_matches = vi_by_key.get(key, [])
            vv = vi_matches[0]["raw_value"] if vi_matches else None
            vi_ref = "" if vv is None else ("(chưa dịch)" if vv == value else vv)
            for term in sorted(hits):
                a = notes.get((term, f, no, key))
                s = senses[(term, a["sense_id"])] if a else {}
                if a:
                    used.add((term, f, no, key))
                dom = domain_of(f)
                rows.append([term, TERMS[term][0], f, no, key, value, vi_ref,
                    "|".join(sorted({h[0] for h in hits[term]})), "|".join(sorted({h[1] for h in hits[term]})),
                    " ".join(variables), dom, "REVIEWED" if a else "INDEX_ONLY",
                    a["sense_id"] if a else "", s.get("concept", ""), s.get("relation", ""), s.get("vietnamese", ""),
                    a["evidence_type"] if a else "", a["confidence"] if a else "",
                    (a.get("note") or "") if a else "Chưa rà soát ngữ nghĩa; khớp theo mẫu chuỗi. Lĩnh vực suy theo tên tệp."])
                st = stats[term]
                st["rows"] += 1; st["files"].add(f); st["domains"][dom] += 1
                st["visible"] += any(h[0] == "visible_word" for h in hits[term])
                if a:
                    st["reviewed"] += 1; st["senses"][a["sense_id"]] += 1
                    st["confidence"][a["confidence"]] += 1
                    st["evidence"][a["evidence_type"]] += 1
                    if a["confidence"] == "Cao" and a["evidence_type"] == "Direct":
                        st["high_confidence_direct"] += 1
                    else:
                        st["independent_review_needed"] += 1
        manifest.append([f, hashlib.sha256(data).hexdigest(), len(occurrences), n_hit, "OK"])
    vi_check = {}
    for term, words in VI_CHECK.items():
        done = [r[6].lower() for r in rows if r[0] == term and "visible_word" in r[7] and r[6] not in ("", "(chưa dịch)")]
        vi_check[term] = {"translated_entries": len(done),
            "contains": {w: sum(bool(re.search(r"(?<!\w)%s(?!\w)" % w, v)) for v in done) for w in words}}
    missing = sorted(set(notes) - used)
    assert not missing, "annotations pointing at keys absent from snapshot: %s" % missing
    for key, files_for_key in key_files.items():
        if len(files_for_key) > 1:
            cross_file_duplicate_keys.add(key)
    duplicate_occurrences = sum(len(occurrences) - 1 for occurrences in key_occurrences.values() if len(occurrences) > 1)
    rows.sort(key=lambda r: (r[0], r[2], r[3]))
    def write(path, header, body):
        with open(path, "w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh, lineterminator="\n"); w.writerow(header); w.writerows(body)
    write(OUT / "GLOSSARY_CONCORDANCE.csv", fields, rows)
    write(HERE / "source_manifest.csv", ["source_file", "sha256", "entries", "matched_entries", "status"], manifest)
    csv_bytes = (OUT / "GLOSSARY_CONCORDANCE.csv").read_bytes()
    csv_gzip = gzip.compress(csv_bytes, mtime=0, compresslevel=9)
    defined_senses = collections.Counter(r["term"] for r in sense_rows)
    identified_senses = {(r["term"], r["sense_id"]) for r in annotation_rows}
    review_confidence = collections.Counter(r["confidence"] for r in annotation_rows)
    review_evidence = collections.Counter(r["evidence_type"] for r in annotation_rows)
    terms_summary = {}
    for t, s in stats.items():
        terms_summary[t] = {
            "rows": s["rows"], "reviewed": s["reviewed"], "visible_rows": s["visible"], "files": len(s["files"]),
            "senses_defined": defined_senses.get(t, 0), "senses_identified": len(s["senses"]),
            "senses": dict(s["senses"]),
            "confidence": {k: s["confidence"].get(k, 0) for k in ("Cao", "Trung bình")},
            "evidence": {k: s["evidence"].get(k, 0) for k in ("Direct", "Structural", "Contextual")},
            "independent_review_needed": s["independent_review_needed"],
            "high_confidence_direct": s["high_confidence_direct"],
            "domains": dict(s["domains"].most_common())}
    summary = {"source_rev": SOURCE_REV, "files_total": len(files), "files_ok": len(files) - len(failed), "failed": failed,
        "entries_total": total_entries, "entries_matched": entries_hit, "rows": len(rows),
        "rows_reviewed": sum(s["reviewed"] for s in stats.values()), "unparsed_lines": unparsed,
        "vi_check": vi_check, "duplicate_keys": sum(1 for c in all_keys.values() if c > 1),
        "duplicate_keys_intra_file": len(intra_duplicate_keys),
        "duplicate_keys_cross_file": len(cross_file_duplicate_keys),
        "duplicate_occurrences": duplicate_occurrences,
        "vi_files_matched": sum(1 for f in files if VI_DIR + "/" + f[7:] in vi_files),
        "terms_count": len(TERMS), "annotations_total": len(annotation_rows),
        "senses_defined": len(sense_rows), "senses_identified": len(identified_senses),
        "review_confidence": {k: review_confidence.get(k, 0) for k in ("Cao", "Trung bình")},
        "review_evidence": {k: review_evidence.get(k, 0) for k in ("Direct", "Structural", "Contextual")},
        "rows_independent_review_needed": sum(s["independent_review_needed"] for s in stats.values()),
        "rows_high_confidence_direct": sum(s["high_confidence_direct"] for s in stats.values()),
        "rows_independent_reviewed": 0,
        "csv_bytes": len(csv_bytes), "csv_sha256": hashlib.sha256(csv_bytes).hexdigest(),
        "csv_gzip_bytes": len(csv_gzip), "csv_gzip_sha256": hashlib.sha256(csv_gzip).hexdigest(),
        "domains": dict(collections.Counter(r[10] for r in rows).most_common()),
        "terms": terms_summary}
    (HERE / "stats.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print({k: v for k, v in summary.items() if k not in ("terms", "unparsed_lines", "domains", "vi_check")}, summary["unparsed_lines"])

if __name__ == "__main__":
    sys.exit(main())
