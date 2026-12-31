#!/usr/bin/env python3
"""Independent checks: every CSV row and every key cited in the docs must exist in the pinned snapshot,
and the published statistics must agree with the CSV and the hand-written TSV judgements."""
import collections, csv, hashlib, json, pathlib, re, subprocess
csv.field_size_limit(10**8)
HERE = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path("documentation/glossary")
ST = json.loads((HERE / "stats.json").read_text(encoding="utf-8"))
def git(*a): return subprocess.run(["git", *a], capture_output=True, check=True).stdout
def tsv(name):
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader((l for l in f if not l.startswith("#")), delimiter="\t", quoting=csv.QUOTE_NONE))
cache, keys = {}, set()
files = [f for f in git("ls-tree", "-r", "-z", "--name-only", ST["source_rev"], "--", "source").decode().split("\0") if f.endswith(".yml")]
for f in files:
    cache[f] = git("show", f"{ST['source_rev']}:{f}").decode("utf-8-sig").splitlines()
    keys.update(m.group(1) for l in cache[f] if (m := re.match(r'^\s*([^\s#:][^:]*):\d*\s*"', l)))
manifest = list(csv.DictReader((HERE / "source_manifest.csv").open(encoding="utf-8")))
assert sorted(r["source_file"] for r in manifest) == sorted(files) and all(r["status"] == "OK" for r in manifest)
# Recompute simple statistics from annotations.tsv independently of build_concordance.py.
ann = tsv("annotations.tsv")
senses = tsv("senses.tsv")
assert len(ann) == ST["rows_reviewed"] == ST["annotations_total"]
assert len(senses) == ST["senses_defined"]
assert len({(r["term"], r["sense_id"]) for r in ann}) == ST["senses_identified"]
assert dict(collections.Counter(r["confidence"] for r in ann)) == {k: v for k, v in ST["review_confidence"].items() if v}
assert dict(collections.Counter(r["evidence_type"] for r in ann)) == {k: v for k, v in ST["review_evidence"].items() if v}
assert sum(1 for r in ann if not (r["confidence"] == "Cao" and r["evidence_type"] == "Direct")) == ST["rows_independent_review_needed"]
assert sum(1 for r in ann if r["confidence"] == "Cao" and r["evidence_type"] == "Direct") == ST["rows_high_confidence_direct"]
assert ST["rows_independent_reviewed"] == 0
# Per-term statistics must agree with annotations.tsv.
by_term = collections.defaultdict(list)
for a in ann:
    by_term[a["term"]].append(a)
for t, v in ST["terms"].items():
    rows_a = by_term.get(t, [])
    assert v["reviewed"] == len(rows_a), t
    assert v["confidence"]["Cao"] == sum(1 for a in rows_a if a["confidence"] == "Cao"), t
    assert v["confidence"]["Trung bình"] == sum(1 for a in rows_a if a["confidence"] == "Trung bình"), t
    assert v["evidence"]["Direct"] == sum(1 for a in rows_a if a["evidence_type"] == "Direct"), t
    assert v["evidence"]["Contextual"] == sum(1 for a in rows_a if a["evidence_type"] == "Contextual"), t
    assert v["evidence"]["Structural"] == sum(1 for a in rows_a if a["evidence_type"] == "Structural"), t
    assert v["independent_review_needed"] == sum(1 for a in rows_a if not (a["confidence"] == "Cao" and a["evidence_type"] == "Direct")), t
    assert v["senses_identified"] == len({a["sense_id"] for a in rows_a}), t
# Every CSV row must exist in the pinned snapshot and match the recorded digest.
csv_path = OUT / "GLOSSARY_CONCORDANCE.csv"
raw = csv_path.read_bytes()
assert len(raw) == ST["csv_bytes"] and hashlib.sha256(raw).hexdigest() == ST["csv_sha256"]
n, bad, seen = 0, 0, set()
csv_reviewed = collections.Counter()
csv_rows_by_term = collections.Counter()
with csv_path.open(encoding="utf-8", newline="") as fh:
    rd = csv.reader(fh); header = next(rd)
    for row in rd:
        n += 1
        if len(row) != len(header): bad += 1; continue
        r = dict(zip(header, row))
        line = cache[r["source_file"]][int(r["source_line"]) - 1]
        ok = line.lstrip().startswith(r["localization_key"] + ":") and f'"{r["english_text"]}"' in line
        bad += not ok
        assert (r["term"], r["localization_key"]) not in seen
        seen.add((r["term"], r["localization_key"]))
        csv_rows_by_term[r["term"]] += 1
        if r["review_status"] == "REVIEWED":
            csv_reviewed[r["term"]] += 1
assert n == ST["rows"] and bad == 0, (n, bad)
for t, v in ST["terms"].items():
    assert v["rows"] == csv_rows_by_term[t], t
    assert v["reviewed"] == csv_reviewed[t], t
assert sum(csv_reviewed.values()) == ST["rows_reviewed"]
# Every key cited in the four Markdown deliverables must exist in the snapshot.
DOCS = ("GLOSSARY_CONCORDANCE.md", "GLOSSARY_EVIDENCE_REPORT.md",
        "GLOSSARY_REVIEW_RECOMMENDATIONS.md", "GLOSSARY_SEMANTIC_MODEL.md")
cited = set()
for md in DOCS:
    text = (OUT / md).read_text(encoding="utf-8")
    assert "DRAFT — NOT APPROVED" in text, md
    cited |= {t for t in re.findall(r"`([A-Za-z0-9_.\-]+)`", text)
              if not t.startswith("_") and ("_desc" in t or t.startswith(("game_concept_", "flavor_"))) and not t.endswith((".py", ".yml", "*"))}
model = (OUT / "GLOSSARY_SEMANTIC_MODEL.md").read_text(encoding="utf-8")
for token in ("Lexeme", "Concept", "Sense", "TermBinding", "Approved", "EU5VH-DATA-001"):
    assert token in model, token
missing = sorted(t for t in cited if t not in keys)
assert not missing, missing
print(f"OK: files={len(files)} rows={n} mismatched=0 reviewed={ST['rows_reviewed']} independent_review_needed={ST['rows_independent_review_needed']} cited_keys_checked={len(cited)}")
