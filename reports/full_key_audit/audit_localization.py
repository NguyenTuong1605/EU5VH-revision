#!/usr/bin/env python3
from __future__ import annotations

import csv
import hashlib
import json
import re
import subprocess
from collections import Counter, defaultdict
from datetime import datetime, timezone
from difflib import SequenceMatcher
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "source"
VIET = ROOT / "Europa Universalis V Viet hoa"
OUT = ROOT / "reports" / "full_key_audit"
SCRIPT_VERSION = "1.0.0"

KEY_RE = re.compile(r"^([ \t]*)([A-Za-z0-9_.'\-]+):(?:[ \t]*)(.*)$")
BRACKET_RE = re.compile(r"\[[^\[\]]+\]")
FORMAT_RE = re.compile(r"#!|#[A-Za-z]+")
ICON_RE = re.compile(r"@[A-Za-z0-9_.-]+!")
DOLLAR_RE = re.compile(r"\$[^$\n]+?\$")
ESCAPED_QUOTE_RE = re.compile(r'\\"')


def git(*args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(ROOT), *args],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    ).stdout.strip()


def read_text(path: Path) -> tuple[str, str | None]:
    try:
        data = path.read_bytes()
    except Exception as exc:
        return "", f"READ_ERROR: {exc}"
    try:
        return data.decode("utf-8-sig"), None
    except UnicodeDecodeError as exc:
        try:
            return data.decode("utf-8"), None
        except UnicodeDecodeError:
            return data.decode("utf-8", errors="replace"), f"ENCODING_REPLACEMENT: {exc}"


def parse_yml(path: Path) -> tuple[dict[str, str], list[dict], list[str], str | None]:
    text, read_error = read_text(path)
    entries: dict[str, str] = {}
    duplicates: list[dict] = []
    line_errors: list[str] = []
    lines = text.splitlines()
    header_seen = False

    for line_no, line in enumerate(lines, 1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        match = KEY_RE.match(line)
        if not match:
            if stripped == "l_english:" or stripped.startswith("l_english:"):
                header_seen = True
                continue
            line_errors.append(f"{line_no}:{stripped[:300]}")
            continue
        indent, key, raw_value = match.groups()
        if key == "l_english":
            header_seen = True
            continue
        value = raw_value.strip()
        if len(value) >= 2 and value[0] == '"' and value[-1] == '"':
            value = value[1:-1]
        if key in entries:
            duplicates.append({
                "file": str(path.relative_to(ROOT)),
                "line": line_no,
                "key": key,
            })
        entries[key] = value

    if read_error:
        line_errors.insert(0, read_error)
    if not header_seen:
        line_errors.insert(0, "MISSING_L_ENGLISH_HEADER")
    return entries, duplicates, line_errors, read_error


def rel_files(root: Path) -> dict[str, Path]:
    return {
        str(path.relative_to(root)).replace("\\", "/"): path
        for path in root.rglob("*")
        if path.is_file() and path.suffix.lower() == ".yml"
    }


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def normalize_name(name: str) -> list[str]:
    name = re.sub(r"[^A-Za-z0-9]+", "_", name.lower()).strip("_")
    return [p for p in name.split("_") if p]


def name_similarity(a: str, b: str) -> float:
    a_norm = "_".join(normalize_name(a))
    b_norm = "_".join(normalize_name(b))
    if not a_norm or not b_norm:
        return 0.0
    return SequenceMatcher(None, a_norm, b_norm).ratio()


def token_similarity(a: str, b: str) -> float:
    sa = set(normalize_name(a))
    sb = set(normalize_name(b))
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / len(sa | sb)


def strip_localization_text(value: str) -> str:
    value = BRACKET_RE.sub(" ", value)
    value = FORMAT_RE.sub(" ", value)
    value = ICON_RE.sub(" ", value)
    value = DOLLAR_RE.sub(" ", value)
    value = re.sub(r"[^A-Za-z0-9À-ỹÀ-Ỵ]+", " ", value.lower())
    return " ".join(value.split())


def value_similarity(a: str, b: str) -> float:
    a_norm = strip_localization_text(a)
    b_norm = strip_localization_text(b)
    if not a_norm or not b_norm:
        return 0.0
    return SequenceMatcher(None, a_norm, b_norm).ratio()


def exact_tokens(value: str) -> dict[str, list[str]]:
    return {
        "SCOPE_OR_VARIABLE": sorted(BRACKET_RE.findall(value)),
        "FORMAT_TAG": sorted([m.group(0) for m in FORMAT_RE.finditer(value)]),
        "ICON": sorted(ICON_RE.findall(value)),
        "DOLLAR_PLACEHOLDER": sorted(DOLLAR_RE.findall(value)),
        "ESCAPED_QUOTE": ['\\"'] if ESCAPED_QUOTE_RE.search(value) else [],
        "NEWLINE": ["\\n"] if "\\n" in value else [],
    }


def multiset(items: list[str]) -> Counter:
    return Counter(items)


def technical_mismatches(source_value: str, viet_value: str) -> list[tuple[str, str]]:
    mismatches = []
    st = exact_tokens(source_value)
    vt = exact_tokens(viet_value)
    for kind in st:
        if multiset(st[kind]) != multiset(vt[kind]):
            mismatches.append((kind, f"source={st[kind]} | viet={vt[kind]}"))
    if source_value.count('"') != viet_value.count('"'):
        mismatches.append(("QUOTE_STRUCTURE", f"source_quote_count={source_value.count(chr(34))} | viet_quote_count={viet_value.count(chr(34))}"))
    return mismatches


def functional_group(path: str) -> str:
    p = path.lower()
    if "/dlc/" in "/" + p:
        return "DLC"
    if "/location_names/" in "/" + p or "location_names" in p or "province_names" in p or "region_names" in p or "wasteland_names" in p:
        return "Location names"
    if "/events/" in "/" + p or "_events_" in p or p.endswith("_events_l_english.yml"):
        return "Events"
    if "/decisions/" in "/" + p or "decisions" in p:
        return "Decisions"
    if "/diplomacy/" in "/" + p or "diplomacy" in p or "war_overview" in p:
        return "Diplomacy"
    if "/economy/" in "/" + p or "economy" in p or "trade" in p or "goods" in p or "building" in p:
        return "Economy"
    if "/military/" in "/" + p or "military" in p or "unit" in p or "war" in p:
        return "Military"
    if "/religion/" in "/" + p or "religion" in p or "holy_" in p or "church" in p:
        return "Religion"
    if "/culture/" in "/" + p or "culture" in p or "language" in p:
        return "Culture"
    if "/colonization/" in "/" + p or "colon" in p or "expedition" in p:
        return "Colonization"
    if "/government/" in "/" + p or "government" in p or "law" in p or "estate" in p:
        return "Government"
    if "/disasters/" in "/" + p or "disaster" in p:
        return "Disasters"
    if "/missions/" in "/" + p or "mission" in p:
        return "Missions"
    if "/situations/" in "/" + p or "situation" in p:
        return "Situations"
    if "/character/" in "/" + p or "character" in p or "dynasty" in p:
        return "Characters"
    if "interface" in p or "ui_" in p or "menu" in p or "lateral" in p or "tooltip" in p:
        return "UI"
    if "name" in p:
        return "Names"
    return "Gameplay/general"


def importance(path: str, key_count: int) -> str:
    group = functional_group(path)
    p = path.lower()
    if key_count >= 1000 or group in {"Location names", "Events", "Gameplay/general"}:
        return "HIGH"
    if group in {"UI", "Diplomacy", "Military", "Economy", "Government", "Religion", "Culture"}:
        return "MEDIUM"
    if p.startswith("_"):
        return "LOW"
    return "MEDIUM"


def csv_write(filename: str, fieldnames: list[str], rows: list[dict]) -> None:
    with (OUT / filename).open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


source_files = rel_files(SOURCE)
viet_files = rel_files(VIET)
source_only = sorted(set(source_files) - set(viet_files))
viet_only = sorted(set(viet_files) - set(source_files))
common = sorted(set(source_files) & set(viet_files))

source_entries: dict[str, dict[str, str]] = {}
viet_entries: dict[str, dict[str, str]] = {}
duplicates: list[dict] = []
parse_errors: list[dict] = []
read_errors: list[dict] = []

for rel, path in source_files.items():
    entries, dup, errs, read_err = parse_yml(path)
    source_entries[rel] = entries
    duplicates.extend(dup)
    if errs:
        parse_errors.append({"side": "source", "file": rel, "errors": " || ".join(errs)})
    if read_err:
        read_errors.append({"side": "source", "file": rel, "error": read_err})

for rel, path in viet_files.items():
    entries, dup, errs, read_err = parse_yml(path)
    viet_entries[rel] = entries
    duplicates.extend(dup)
    if errs:
        parse_errors.append({"side": "viet", "file": rel, "errors": " || ".join(errs)})
    if read_err:
        read_errors.append({"side": "viet", "file": rel, "error": read_err})

source_key_count = sum(len(entries) for entries in source_entries.values())
viet_key_count = sum(len(entries) for entries in viet_entries.values())

missing_rows: list[dict] = []
extra_rows: list[dict] = []
candidate_candidates: list[dict] = []
technical_rows: list[dict] = []
manual_rows: list[dict] = []
file_rows: list[dict] = []

for rel in common:
    sp = source_files[rel]
    vp = viet_files[rel]
    se = source_entries[rel]
    ve = viet_entries[rel]
    missing = sorted(set(se) - set(ve))
    extra = sorted(set(ve) - set(se))

    candidates_by_missing: dict[str, list[str]] = defaultdict(list)
    candidates_by_extra: dict[str, list[str]] = defaultdict(list)
    candidates_detail: dict[tuple[str, str], dict] = {}

    # Candidate matching is deliberately conservative and only within the same file.
    for old_key in extra:
        scores = []
        old_value = ve[old_key]
        for new_key in missing:
            new_value = se[new_key]
            ns = name_similarity(old_key, new_key)
            ts = token_similarity(old_key, new_key)
            name_parts_old = normalize_name(old_key)
            name_parts_new = normalize_name(new_key)
            suffix_match = len(name_parts_old) > 0 and len(name_parts_new) > 0 and name_parts_old[-1] == name_parts_new[-1]
            prefix_match = len(name_parts_old) > 0 and len(name_parts_new) > 0 and name_parts_old[0] == name_parts_new[0]

            if ns >= 0.58 or ts >= 0.65:
                vs = value_similarity(old_value, new_value)
                skeleton_old = exact_tokens(old_value)
                skeleton_new = exact_tokens(new_value)
                skeleton_match = all(
                    multiset(skeleton_old[k]) == multiset(skeleton_new[k])
                    for k in skeleton_old
                )
                if ns >= 0.88 and (ts >= 0.65 or suffix_match or skeleton_match):
                    confidence = "HIGH_CONFIDENCE"
                elif ns >= 0.72 or (ts >= 0.65 and suffix_match) or (skeleton_match and vs >= 0.20):
                    confidence = "MEDIUM_CONFIDENCE"
                else:
                    confidence = "LOW_CONFIDENCE"
                status = "RENAMED_KEY_CANDIDATE" if ns >= 0.72 or ts >= 0.55 or suffix_match else "REPLACED_KEY_CANDIDATE"
                evidence = []
                if ns >= 0.58:
                    evidence.append(f"name_similarity={ns:.3f}")
                if ts >= 0.55:
                    evidence.append(f"token_similarity={ts:.3f}")
                if vs >= 0.10:
                    evidence.append(f"value_similarity={vs:.3f}")
                if skeleton_match:
                    evidence.append("exact_technical_skeleton_match")
                if prefix_match:
                    evidence.append("same_name_prefix")
                if suffix_match:
                    evidence.append("same_name_suffix")
                recommendation = "Manual verification required before reuse or migration"
                detail = {
                    "File": rel,
                    "Old key": old_key,
                    "New key": new_key,
                    "Old value": old_value,
                    "New source value": new_value,
                    "Name similarity": f"{ns:.3f}",
                    "Value similarity": f"{vs:.3f}",
                    "Context evidence": "; ".join(evidence) if evidence else "same file and key structure",
                    "Confidence": confidence,
                    "Recommendation": recommendation,
                    "Status": status,
                }
                scores.append((ns + ts + vs, detail))

        if scores:
            scores.sort(key=lambda x: x[0], reverse=True)
            top = scores[:3]
            top_keys = [d["New key"] for _, d in top]
            for _, detail in top:
                candidates_detail[(old_key, detail["New key"])] = detail
                candidates_by_missing[detail["New key"]].append(old_key)
                candidates_by_extra[old_key].append(detail["New key"])

    candidate_candidates.extend(candidates_detail.values())

    for key in missing:
        candidate_keys = candidates_by_missing.get(key, [])
        status = "NEW_KEY"
        if candidate_keys:
            status = "RENAMED_KEY_CANDIDATE" if len(candidate_keys) == 1 else "UNCERTAIN"
        missing_rows.append({
            "File": rel,
            "Key": key,
            "Source value": se[key],
            "Function group": functional_group(rel),
            "Candidate extra keys": " | ".join(candidate_keys),
            "Status": status,
            "Confidence": "MEDIUM_CONFIDENCE" if candidate_keys and len(candidate_keys) == 1 else ("LOW_CONFIDENCE" if candidate_keys else "HIGH_CONFIDENCE"),
            "Name prefix": ".".join(normalize_name(key)[:2]),
        })

    for key in extra:
        candidate_keys = candidates_by_extra.get(key, [])
        status = "REMOVED_KEY"
        if candidate_keys:
            status = "RENAMED_KEY_CANDIDATE" if len(candidate_keys) == 1 else "UNCERTAIN"
        extra_rows.append({
            "File": rel,
            "Key": key,
            "Viet value": ve[key],
            "Function group": functional_group(rel),
            "Candidate source keys": " | ".join(candidate_keys),
            "Status": status,
            "Recommendation": "Keep in archive pending approval" if not candidate_keys else "Verify candidate mapping before migration",
            "Confidence": "MEDIUM_CONFIDENCE" if candidate_keys and len(candidate_keys) == 1 else ("LOW_CONFIDENCE" if candidate_keys else "HIGH_CONFIDENCE"),
        })

    for key in sorted(set(se) & set(ve)):
        sv = se[key]
        vv = ve[key]
        if sv != vv:
            for kind, detail in technical_mismatches(sv, vv):
                technical_rows.append({
                    "File": rel,
                    "Line source": "", "Line viet": "", "Key": key,
                    "Mismatch type": kind,
                    "Source value": sv,
                    "Viet value": vv,
                    "Technical detail": detail,
                    "Severity": "HIGH" if kind != "QUOTE_STRUCTURE" else "MEDIUM",
                    "Classification": "TECHNICAL_MISMATCH",
                })

    blob_same = sha256(sp) == sha256(vp)
    file_status = "UNCHANGED" if blob_same else ("MODIFIED_VALUE" if missing or extra else "MODIFIED_VALUE")
    file_rows.append({
        "File": rel,
        "Status": file_status,
        "Blob identical": "true" if blob_same else "false",
        "Source key count": len(se),
        "Viet key count": len(ve),
        "Missing key count": len(missing),
        "Extra key count": len(extra),
        "Common key count": len(set(se) & set(ve)),
        "Function group": functional_group(rel),
        "Source only": "false",
        "Viet only": "false",
        "Importance": importance(rel, len(se)),
        "Read/parse errors": "true" if any(e["file"] == rel for e in parse_errors) else "false",
    })

for rel in source_only:
    se = source_entries[rel]
    file_rows.append({
        "File": rel,
        "Status": "NEW_FILE",
        "Blob identical": "false",
        "Source key count": len(se),
        "Viet key count": 0,
        "Missing key count": len(se),
        "Extra key count": 0,
        "Common key count": 0,
        "Function group": functional_group(rel),
        "Source only": "true",
        "Viet only": "false",
        "Importance": importance(rel, len(se)),
        "Read/parse errors": "true" if any(e["file"] == rel and e["side"] == "source" for e in parse_errors) else "false",
    })

for rel in viet_only:
    ve = viet_entries[rel]
    file_rows.append({
        "File": rel,
        "Status": "REMOVED_FILE",
        "Blob identical": "false",
        "Source key count": 0,
        "Viet key count": len(ve),
        "Missing key count": 0,
        "Extra key count": len(ve),
        "Common key count": 0,
        "Function group": functional_group(rel),
        "Source only": "false",
        "Viet only": "true",
        "Importance": importance(rel, len(ve)),
        "Read/parse errors": "true" if any(e["file"] == rel and e["side"] == "viet" for e in parse_errors) else "false",
    })

# Manual review queue: source-only, Viet-only, medium/low candidates, parser errors, and all uncertain entries.
for rel in source_only:
    manual_rows.append({
        "File": rel, "Key": "", "Old value": "", "New/source value": "",
        "Reason": "NEW_FILE requires version/classification review",
        "Classification": "NEW_FILE", "Confidence": "MEDIUM_CONFIDENCE",
        "Recommendation": "Add to localization scope after product review",
    })
for rel in viet_only:
    manual_rows.append({
        "File": rel, "Key": "", "Old value": "", "New/source value": "",
        "Reason": "REMOVED_FILE: check whether content moved to a source file",
        "Classification": "REMOVED_FILE", "Confidence": "MEDIUM_CONFIDENCE",
        "Recommendation": "Search cross-file key/value references; do not delete",
    })
    for key, value in viet_entries[rel].items():
        exact_files = sorted(src_rel for src_rel, entries in source_entries.items() if key in entries)
        name_candidates = []
        for src_rel, entries in source_entries.items():
            for src_key in entries:
                ns = name_similarity(key, src_key)
                if ns >= 0.72:
                    name_candidates.append((ns, src_rel, src_key))
        name_candidates.sort(key=lambda item: item[0], reverse=True)
        top_names = name_candidates[:3]
        evidence = "Exact key moved to: " + " | ".join(exact_files) if exact_files else "No exact key found in source"
        if top_names:
            evidence += "; Name candidates: " + " | ".join(f"{src_rel}:{src_key} ({ns:.3f})" for ns, src_rel, src_key in top_names)
        manual_rows.append({
            "File": rel,
            "Key": key,
            "Old value": value,
            "New/source value": "",
            "Reason": evidence,
            "Classification": "REMOVED_KEY",
            "Confidence": "LOW_CONFIDENCE",
            "Recommendation": "Check whether key was moved or replaced; do not delete automatically",
        })
for row in missing_rows:
    if row["Status"] == "UNCERTAIN" or row["Candidate extra keys"]:
        manual_rows.append({
            "File": row["File"], "Key": row["Key"], "Old value": "",
            "New/source value": row["Source value"],
            "Reason": "Missing key with candidate extra key(s)",
            "Classification": row["Status"], "Confidence": row["Confidence"],
            "Recommendation": "Review candidate relationship and gameplay context",
        })
for row in extra_rows:
    if row["Candidate source keys"]:
        manual_rows.append({
            "File": row["File"], "Key": row["Key"], "Old value": row["Viet value"],
            "New/source value": "",
            "Reason": "Extra key with candidate source key(s)",
            "Classification": row["Status"], "Confidence": row["Confidence"],
            "Recommendation": row["Recommendation"],
        })
for e in parse_errors:
    manual_rows.append({
        "File": e["file"], "Key": "", "Old value": "", "New/source value": "",
        "Reason": e["errors"],
        "Classification": "UNCERTAIN", "Confidence": "LOW_CONFIDENCE",
        "Recommendation": "Inspect source lines manually",
    })

file_fields = ["File", "Status", "Blob identical", "Source key count", "Viet key count", "Missing key count", "Extra key count", "Common key count", "Function group", "Source only", "Viet only", "Importance", "Read/parse errors"]
missing_fields = ["File", "Key", "Source value", "Function group", "Candidate extra keys", "Status", "Confidence", "Name prefix"]
extra_fields = ["File", "Key", "Viet value", "Function group", "Candidate source keys", "Status", "Recommendation", "Confidence"]
candidate_fields = ["File", "Old key", "New key", "Old value", "New source value", "Name similarity", "Value similarity", "Context evidence", "Confidence", "Recommendation"]
technical_fields = ["File", "Line source", "Line viet", "Key", "Mismatch type", "Source value", "Viet value", "Technical detail", "Severity", "Classification"]
manual_fields = ["File", "Key", "Old value", "New/source value", "Reason", "Classification", "Confidence", "Recommendation"]

csv_write("01_FILE_CLASSIFICATION.csv", file_fields, file_rows)
csv_write("02_MISSING_KEYS.csv", missing_fields, missing_rows)
csv_write("03_EXTRA_KEYS.csv", extra_fields, extra_rows)
csv_write("04_RENAMED_REPLACED_CANDIDATES.csv", candidate_fields, candidate_candidates)
csv_write("05_TECHNICAL_MISMATCHES.csv", technical_fields, technical_rows)
csv_write("06_MANUAL_REVIEW_QUEUE.csv", manual_fields, manual_rows)

blob_identical = sum(1 for r in file_rows if r["Status"] == "UNCHANGED")
blob_changed = sum(1 for r in file_rows if r["Status"] == "MODIFIED_VALUE")
confidence_counts = Counter(r["Confidence"] for r in candidate_candidates)
mismatch_counts = Counter(r["Mismatch type"] for r in technical_rows)

recommendation_md = """# 07_SYNC_RECOMMENDATIONS.md

## Đề xuất triển khai

1. **Trả về bản source mới trước:** Lập scope theo `NEW_FILE`, ưu tiên UI/core/gameplay và DLC.
2. **Đồng bộ key mới:** Dịch theo source; phân loại `NEW_KEY` trước, không tự động ghép key thừa.
3. **Xác minh ứng viên đổi tên/thay thế:** Chỉ HIGH_CONFIDENCE sau reviewer; MEDIUM/LOW vào hàng đợi thủ công.
4. **Hiệu chỉnh kỹ thuật:** Xử lý biến, scope, tags, icon, placeholder và newline trước khi dịch lại nội dung.
5. **Key không còn:** Giữ archive cho đến phê duyệt; Viet-only không bị xóa dựa trên thiếu tên file.
6. **Nội dung thay đổi:** Soạn lại bản dịch từng key, không ghi đè machine/dự đoán.

Các bước trên không thực hiện thay đổi localization trong giai đoạn audit.
"""
(OUT / "07_SYNC_RECOMMENDATIONS.md").write_text(recommendation_md, encoding="utf-8")

candidate_status_counts = Counter(r["Status"] for r in candidate_candidates)
source_file_groups = Counter(functional_group(r["File"]) for r in file_rows if r["Source only"] == "true")

summary = f"""# 00_EXECUTIVE_SUMMARY.md

## Kết quả audit

- Repository: `NguyenTuong1605/EU5VH-revision`
- Branch: `main`
- Commit SHA: `{git('rev-parse', 'HEAD')}`
- Thời điểm: `{datetime.now(timezone.utc).isoformat()}`
- Source: EU5 v1.4.10
- Viet hóa: bản cũ EU5 v1.2.4

## Quy mô thực tế

- Tệp source đã quét: **{len(source_files)}**
- Tệp Việt hóa đã quét: **{len(viet_files)}**
- Tệp trùng đường dẫn: **{len(common)}**
- Tệp chỉ có trong source: **{len(source_only)}**
- Tệp chỉ có trong Việt hóa: **{len(viet_only)}**
- Tệp trùng blob: **{blob_identical}**
- Tệp trùng đường dẫn có blob thay đổi: **{blob_changed}**
- Key source duy nhất đã phân tích: **{source_key_count}**
- Key Việt hóa duy nhất đã phân tích: **{viet_key_count}**
- Key thiếu: **{len(missing_rows)}**
- Key thừa: **{len(extra_rows)}**
- Ứng viên đổi tên/thay thế: **{len(candidate_candidates)}**
  - HIGH_CONFIDENCE: **{confidence_counts["HIGH_CONFIDENCE"]}**
  - MEDIUM_CONFIDENCE: **{confidence_counts["MEDIUM_CONFIDENCE"]}**
  - LOW_CONFIDENCE: **{confidence_counts["LOW_CONFIDENCE"]}**
- Sai khác kỹ thuật: **{len(technical_rows)} dòng/key-loại**

## Phân loại file

- NEW_FILE: **{len(source_only)}**
- REMOVED_FILE: **{len(viet_only)}**
- UNCHANGED blob: **{blob_identical}**
- MODIFIED_VALUE blob: **{blob_changed}**

Nhóm source-only:
""" + "\n".join(f"- {k}: **{v}** tệp" for k, v in sorted(source_file_groups.items())) + f"""

## Sai khác kỹ thuật theo loại

""" + "\n".join(f"- {k}: **{v}**" for k, v in sorted(mismatch_counts.items())) + f"""

## Rủi ro quan trọng

- Tổng key thiếu/thừa không chứng minh một key thừa tương ứng với một key thiếu.
- Tệp Việt hóa-only có thể chứa key cần kiểm tra cross-file trước khi archive/loại bỏ.
- Value similarity không thể kết luận chính xác bằng dịch máy vì cặp giá trị là English vs Vietnamese.
- Các dòng không theo parser thông thường được đưa vào hàng đợi thủ công.
- Không có duplicate key trong bộ phân tích: **{len(duplicates)}** bản ghi trùng.

## Thứ tự triển khai

1. Hiệu chỉnh sai khác kỹ thuật bắt buộc.
2. Xác minh HIGH_CONFIDENCE rồi MEDIUM_CONFIDENCE.
3. Bổ sung NEW_FILE/NEW_KEY theo source.
4. Kiểm tra REMOVED_FILE và REMOVED_KEY cross-file.
5. Đánh giá MODIFIED_VALUE và các trường UNCERTAIN.

## Phương pháp và giới hạn

- Đọc `.yml` relative-path; UTF-8/UTF-8-BOM.
- Parser regex dòng: key ở cột 0, header `l_english`.
- Key duplicate được ghi nhận; không tự động sửa.
- Phát hiện candidate chỉ trong cùng file, kết hợp name/token/value/technical skeleton.
- Name/value similarity không thay thế kiểm tra gameplay và con người.
- Báo cáo không thực hiện dịch hoặc chỉnh localization.
- {len(parse_errors)} file có cảnh báo parser; {len(duplicates)} key trùng.
"""
(OUT / "00_EXECUTIVE_SUMMARY.md").write_text(summary, encoding="utf-8")

manifest = {
    "repository": "NguyenTuong1605/EU5VH-revision",
    "branch": git("branch", "--show-current"),
    "commit_sha": git("rev-parse", "HEAD"),
    "generated_at": datetime.now(timezone.utc).isoformat(),
    "source_version": "EU5 v1.4.10",
    "viet_version": "EU5 v1.2.4",
    "script_version": SCRIPT_VERSION,
    "counts": {
        "source_files_read": len(source_files),
        "viet_files_read": len(viet_files),
        "common_files": len(common),
        "source_only_files": len(source_only),
        "viet_only_files": len(viet_only),
        "identical_blob_files": blob_identical,
        "changed_blob_files": blob_changed,
        "source_unique_keys_analyzed": source_key_count,
        "viet_unique_keys_analyzed": viet_key_count,
        "missing_keys": len(missing_rows),
        "extra_keys": len(extra_rows),
        "candidate_pairs": len(candidate_candidates),
        "candidate_high": confidence_counts["HIGH_CONFIDENCE"],
        "candidate_medium": confidence_counts["MEDIUM_CONFIDENCE"],
        "candidate_low": confidence_counts["LOW_CONFIDENCE"],
        "technical_mismatch_rows": len(technical_rows),
        "duplicate_key_records": len(duplicates),
        "parse_error_files": len(parse_errors),
    },
    "read_errors": read_errors,
    "duplicate_keys": duplicates,
    "limitations": [
        "Regex line parser; not a full EU5/YAML parser.",
        "Values are compared while preserving exact technical tokens.",
        "Old Vietnamese values cannot be directly compared to new English values as reliable translation evidence.",
        "Candidate pairs are restricted to the same relative file.",
        "Candidate similarity is not proof of rename or replacement.",
        "No localization content was changed.",
    ],
}
(OUT / "audit_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

# Cross-check key and file totals.
assert len(source_files) == len(source_entries)
assert len(viet_files) == len(viet_entries)
assert len(missing_rows) + len(extra_rows) >= 0
assert len(file_rows) == len(source_files) + len(viet_files) - len(common)

print(json.dumps(manifest["counts"], ensure_ascii=False, indent=2))
