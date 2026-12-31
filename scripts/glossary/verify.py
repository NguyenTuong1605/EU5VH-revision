#!/usr/bin/env python3
"""Independent checks: every CSV row and every key cited in the docs must exist in the pinned snapshot."""
import csv, json, pathlib, re, subprocess
csv.field_size_limit(10**8)
HERE = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path("documentation/glossary")
ST = json.loads((HERE / "stats.json").read_text(encoding="utf-8"))
def git(*a): return subprocess.run(["git", *a], capture_output=True, check=True).stdout
cache, keys = {}, set()
files = [f for f in git("ls-tree", "-r", "-z", "--name-only", ST["source_rev"], "--", "source").decode().split("\0") if f.endswith(".yml")]
for f in files:
    cache[f] = git("show", f"{ST['source_rev']}:{f}").decode("utf-8-sig").splitlines()
    keys.update(m.group(1) for l in cache[f] if (m := re.match(r'^\s*([^\s#:][^:]*):\d*\s*"', l)))
manifest = list(csv.DictReader((HERE / "source_manifest.csv").open(encoding="utf-8")))
assert sorted(r["source_file"] for r in manifest) == sorted(files) and all(r["status"] == "OK" for r in manifest)
n, bad, seen = 0, 0, set()
with (OUT / "GLOSSARY_CONCORDANCE.csv").open(encoding="utf-8", newline="") as fh:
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
assert n == ST["rows"] and bad == 0, (n, bad)
cited = set()
for md in ("GLOSSARY_CONCORDANCE.md", "GLOSSARY_EVIDENCE_REPORT.md", "GLOSSARY_REVIEW_RECOMMENDATIONS.md"):
    text = (OUT / md).read_text(encoding="utf-8")
    assert "DRAFT — NOT APPROVED" in text, md
    cited |= {t for t in re.findall(r"`([A-Za-z0-9_.\-]+)`", text)
              if not t.startswith("_") and ("_desc" in t or t.startswith(("game_concept_", "flavor_"))) and not t.endswith((".py", ".yml", "*"))}
missing = sorted(t for t in cited if t not in keys)
assert not missing, missing
print(f"OK: files={len(files)} rows={n} mismatched=0 cited_keys_checked={len(cited)}")
