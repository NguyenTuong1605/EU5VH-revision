#!/usr/bin/env python3
"""Render the four Markdown deliverables from stats.json, the TSV judgements and the CSV.

Run after build_concordance.py, from the repository root:
    python3 -I scripts/glossary/render_docs.py
"""
import collections, csv, json, pathlib
csv.field_size_limit(10**8)
HERE = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path("documentation/glossary")
ST = json.loads((HERE / "stats.json").read_text(encoding="utf-8"))
T = ST["terms"]
def tsv(n):
    with (HERE / n).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader((l for l in f if not l.startswith("#")), delimiter="\t", quoting=csv.QUOTE_NONE))
SENSES, NOTES = tsv("senses.tsv"), tsv("annotations.tsv")
ROWS = {}
with (OUT / "GLOSSARY_CONCORDANCE.csv").open(encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f):
        if r["review_status"] == "REVIEWED":
            ROWS[r["term"], r["localization_key"]] = r
            ROWS[r["term"], r["source_file"], int(r["source_line"]), r["localization_key"]] = r
HEAD = "> **Trạng thái: DRAFT — NOT APPROVED.** Không thuật ngữ nào được phê duyệt bởi tài liệu này.\n"
def clip(s, n=200):
    s = s.replace("|", "\\|")
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + " …"
def fmt(n): return f"{n:,}".replace(",", ".")
def keys_of(term, sid=None):
    return [a for a in NOTES if a["term"] == term and (sid is None or a["sense_id"] == sid)]
def cite(term, sid=None, n=3):
    order = {"Direct": 0, "Structural": 1, "Contextual": 2, "Inference": 3}
    out = []
    for a in sorted(keys_of(term, sid), key=lambda a: order[a["evidence_type"]])[:n]:
        r = ROWS.get(
            (term, a["source_file"], int(a["source_line"]), a["key"]),
            ROWS.get((term, a["key"]), {}),
        )
        out.append(f"`{a['key']}` ({r['source_file'][7:].replace('_l_english.yml','')})")
    return "; ".join(out)
def pct(a, b): return f"{a / b * 100:.2f}%" if b else "0.00%"
def term_conf(t):
    c = T[t]["confidence"]
    return f"{c.get('Cao', 0)} / {c.get('Trung bình', 0)}"
def term_ev(t):
    e = T[t]["evidence"]
    return f"{e.get('Direct', 0)} / {e.get('Contextual', 0)} / {e.get('Structural', 0)}"
def sense_rows(t):
    return [s for s in SENSES if s["term"] == t]
def sense_note_stats(t, sid):
    ns = [a for a in NOTES if a["term"] == t and a["sense_id"] == sid]
    c = collections.Counter(a["confidence"] for a in ns)
    e = collections.Counter(a["evidence_type"] for a in ns)
    indep = sum(1 for a in ns if not (a["confidence"] == "Cao" and a["evidence_type"] == "Direct"))
    return len(ns), c, e, indep
def cluster_summary(terms):
    rows = sum(T[t]["rows"] for t in terms)
    reviewed = sum(T[t]["reviewed"] for t in terms)
    senses = sum(T[t]["senses_identified"] for t in terms)
    cao = sum(T[t]["confidence"].get("Cao", 0) for t in terms)
    tb = sum(T[t]["confidence"].get("Trung bình", 0) for t in terms)
    d = sum(T[t]["evidence"].get("Direct", 0) for t in terms)
    c = sum(T[t]["evidence"].get("Contextual", 0) for t in terms)
    s = sum(T[t]["evidence"].get("Structural", 0) for t in terms)
    indep = sum(T[t]["independent_review_needed"] for t in terms)
    return {"rows": rows, "reviewed": reviewed, "senses": senses, "cao": cao, "tb": tb,
            "direct": d, "contextual": c, "structural": s, "independent": indep}

GROUPS = [
 ("Chính trị và chính quyền", ["Country","Nation","State","Ruler","Monarch","Monarchy","King"]),
 ("Ngoại giao", ["Subject","Vassal","Tributary","Overlord","Personal Union","Annexation","Integration"]),
 ("Địa lý và lãnh thổ", ["Location","Province","Area","Region","Core"]),
 ("Dân cư và đẳng cấp", ["Pop","Population","Pop Type / Social Class","Estate","Nobility","Noble","Clergy","Cleric","Burghers","Commoners","Peasants"]),
 ("Quân sự", ["Levy","Regiment","Standing Army","Regular Army"]),
 ("Chỉ số và quan hệ", ["Stability","Legitimacy","Prestige","Opinion","Trust"]),
 ("Quyền lực và quản trị", ["Authority","Power","Control","Proximity"]),
 ("Tôn giáo và kinh tế", ["Religion","Faith","Industry"]),
]
assert sorted(t for _, l in GROUPS for t in l) == sorted(T)
TERM_ORDER = [t for _, l in GROUPS for t in l]
RELATED_SCOPE = {"Nation","King","Overlord","Pop Type / Social Class","Noble","Cleric","Regular Army","Trust","Religion"}
def scope_of(t): return "liên quan" if t in RELATED_SCOPE else "Glossary/Queue"
MULTI = [t for t in TERM_ORDER if len(T[t]["senses"]) > 1]

CLUSTERS = [
 ("Subject / Vassal / Tributary / Overlord", ["Subject", "Vassal", "Tributary", "Overlord"]),
 ("Country / State / Nation", ["Country", "State", "Nation"]),
 ("Estate / Commoners / Peasants / Pop Type", ["Estate", "Commoners", "Peasants", "Pop Type / Social Class"]),
 ("Levy / Regiment / Standing Army", ["Levy", "Regiment", "Standing Army"]),
 ("Control / Proximity", ["Control", "Proximity"]),
 ("Opinion / Trust", ["Opinion", "Trust"]),
 ("Annexation / Integration", ["Annexation", "Integration"]),
]
CLUSTER_GUIDE = {
 "Subject / Vassal / Tributary / Overlord": {
  "questions": [
   "Subject (nghĩa phụ thuộc) có phải khái niệm bao trùm mọi Country lệ thuộc một Overlord không? Ba nghĩa people/topic/liable có bị loại khỏi phạm vi thuật ngữ không?",
   "Vassal và Tributary có phải hai Subject Type riêng biệt? Tributary có bị dịch nhầm thành “chư hầu” không? Nghĩa “phụ lưu” của Tributary có bị lẫn không?",
   "Overlord có đối ứng với mọi Subject (không riêng Vassal) không? Có bỏ sót từ đồng nghĩa như liege/suzerain không?",
   "Các Subject Type khác (March, Dominion, Fiefdom, Appanage, Colonial Nation, Tusi…) có bị bỏ khỏi Tầng 1 không?"],
  "evidence": "Đối chiếu `game_concept_subject`, `game_concept_subject_desc`, `vassal_desc`, `tributary_desc`, `game_concept_overlord_desc` và các key trong `subject_interactions_l_english.yml`; kiểm tra trực tiếp cả entry ngoài tập đã rà soát nếu mở rộng mẫu."},
 "Country / State / Nation": {
  "questions": [
   "Country có gồm cả thực thể không lãnh thổ/không định cư (army based, society of pops…) không? Có bị dùng lẫn với State không?",
   "State có đúng 4 nghĩa polity/apparatus/condition/compound không? “Nhà nước” cho apparatus và polity có cần tách ngữ cảnh không? condition và compound có bị coi là thuật ngữ chính trị không?",
   "Nation có phải chỉ là cách gọi văn xuôi cho Country/dân tộc (không có mô tả concept riêng) không? “Dân tộc” xuất hiện trong ngữ cảnh nào?",
   "Bao phủ Tầng 2 của Country/State/Nation rất thấp (0,12%–1,21%); không được suy rộng kết luận nghĩa từ số dòng đã đọc."],
  "evidence": "Đối chiếu `game_concept_country`, `game_concept_country_desc`, `game_concept_nation`, `game_concept_integration_desc` và các entry State đã rà soát (apparatus/polity/condition/compound) trong các tệp sự kiện, luật, chính phủ; kiểm tra thêm key ngoài mẫu nếu có kế hoạch chọn mẫu."},
 "Estate / Commoners / Peasants / Pop Type": {
  "questions": [
   "Estate (interest_group) khác Estate (property — điền trang/tài sản đất đai) như thế nào? Có dòng nào bị xếp nhầm nghĩa không?",
   "Commoners có đúng là nhãn hiển thị của Estate `peasants_estate` không? Khác gì với social_prose “thường dân” và với Pop Type Peasants?",
   "Peasants là Pop Type và/hoặc văn xuôi lịch sử; có bị dùng thay cho Estate Commoners không?",
   "Pop Type / Social Class (nhãn hiển thị “Social Class”) có bị gộp với Estate không? Có liên quan gì tới Nobility/Noble, Clergy/Cleric, Burghers?",
   "Lựa chọn tiếng Việt cho Commoners (Bình dân/Thường dân/Thứ dân) và cách tách Estate/Pop Type vẫn chờ Project Owner; rà soát độc lập chỉ kiểm tra nghĩa, không tự quyết định từ."],
  "evidence": "Đối chiếu `peasants_estate`, `peasants_estate_desc`, `peasants`, `game_concept_estate`, `game_concept_pop_type`, `game_concept_pop`, `game_concept_population`; kiểm tra hàm hiển thị Estate/PopType và các key commoners/peasants; lưu ý 30/32 dòng Commoners có tin cậy Trung bình."},
 "Levy / Regiment / Standing Army": {
  "questions": [
   "Levy (unit) là đơn vị quân do Pop cung cấp khi gọi không? Nghĩa tài chính tax_prose (“đánh thuế/thu”) có bị gộp nhầm không?",
   "Regiment là đơn vị cấu thành Army gồm levy/mercenary/regular; có đồng nhất với Levy hoặc với Standing Army không?",
   "Standing Army có phải lực lượng thường trực do Regular Regiment hợp thành, đối lập Levy không? Không có concept riêng; liên kết Regular Army thế nào?",
   "Cách dịch “raise levies” (trưng tập quân) và việc cấm “thuế” cho nghĩa quân sự Levy có nhất quán không? Có cần kiểm tra thêm Mercenary không?"],
  "evidence": "Đối chiếu `game_concept_levy`, `game_concept_regiment`, `game_concept_regular_regiment_desc`, `game_concept_regular_army` và các entry raise levies/tax prose; lưu ý 30/39 dòng cluster chỉ có bằng chứng Contextual/Structural dù tin cậy Cao."},
 "Control / Proximity": {
  "questions": [
   "Control có 3 nghĩa: location_value (chỉ số kiểm soát của owner, tối đa phụ thuộc Proximity), controller (ai chiếm giữ) và general (văn xuôi/động từ) không?",
   "Proximity có 2 nghĩa: mechanic (độ gần hành chính tới thủ đô, đầu vào của Control tối đa) và general (sự gần gũi) không?",
   "Owner và controller của một Location có bị nhầm khi dịch Control/controlled không?",
   "Cách dịch “Độ kiểm soát”, “Độ tiếp cận”, “Độ gần”, “Độ liên thông” cần tách khỏi Connectivity; các dòng Trung bình (32/53) cần kiểm tra ngữ cảnh kỹ."],
  "evidence": "Đối chiếu `game_concept_control`, `game_concept_location_desc`, `game_concept_proximity`, `trading_links_desc` và các entry về location owner/controller; kiểm tra thêm khái niệm Connectivity nếu xuất hiện."},
 "Opinion / Trust": {
  "questions": [
   "Opinion có 2 nghĩa: relation_score (mức thích/ghét trong quan hệ) và viewpoint (ý kiến/quan điểm của người) không? Có dòng nào bị xếp nhầm không?",
   "Trust có 2 nghĩa: relation_score (kỳ vọng hành xử trung thực) và general (lòng tin/đáng tin) không?",
   "Hai chỉ số Opinion và Trust có bị gộp hoặc dùng lẫn trong đề xuất tiếng Việt không? “Thiện cảm” và “Tin cậy” có ổn định khi đứng cạnh “ý kiến/quan điểm” không?",
   "25/25 dòng Opinion có tin cậy Cao nhưng 22/25 chỉ dựa vào Contextual; cần kiểm tra ngữ cảnh thay vì tin vào nhãn tin cậy."],
  "evidence": "Đối chiếu `game_concept_opinion`, `game_concept_trust`, `rus_intellectual_movements_decision.desc`, `flavor_kor.12.b.entry` và các entry ngoại giao/estate/decision liên quan."},
 "Annexation / Integration": {
  "questions": [
   "Annexation có 2 nghĩa: absorb_subject (Overlord tiếp quản hoàn toàn Subject; Subject ngừng tồn tại — cấp Country) và territorial (sáp nhập/thôn tính lãnh thổ nói chung) không?",
   "Integration có 3 nghĩa: location_status (trạng thái Integrated của Location trong thang colonized/conquered/integrated/core), annex_prose (văn xuôi dùng “integration” cho sáp nhập một thực thể) và general (hòa nhập/kết hợp) không?",
   "Integration annex_prose chồng lấn với Annexation; làm sao gắn TermBinding theo ngữ cảnh để không dịch “integration” thành “hợp nhất” trong câu về sáp nhập chủ thể?",
   "Phân biệt Sáp nhập (Annexation/absorb_subject), Hợp nhất (Integration/location_status) và Hội nhập/Tích hợp (general); 22/38 dòng Trung bình, 33/38 cần rà soát độc lập."],
  "evidence": "Đối chiếu `game_concept_annexation`, `game_concept_integration`, `game_concept_integration_desc`, `diplomatic_annex.1.desc`, `game_concept_overlord_desc` và các entry về trạng thái Integration Status của Location; đây là cụm chồng lấn nghĩa cao nhất."},
}

def term_stats_row(t, group=None):
    cells = ([group] if group is not None else []) + [
        t, scope_of(t), fmt(T[t]["rows"]), fmt(T[t]["reviewed"]), pct(T[t]["reviewed"], T[t]["rows"]),
        str(T[t]["senses_identified"]), term_conf(t), term_ev(t),
        fmt(T[t]["independent_review_needed"]), str(T[t]["files"]), fmt(T[t]["visible_rows"])]
    return "| " + " | ".join(cells) + " |\n"

# ---------------------------------------------------------------- concordance
c = [f"# EU5VH — Glossary Concordance (Evidence Pass 2)\n\n{HEAD}",
f"""## 1. Phương pháp khảo sát

```
{ST['files_total']} tệp source/**/*.yml  @ {ST['source_rev'][:7]}
        │
        ▼
Tầng 1 — Chỉ mục (tự động, toàn bộ): {fmt(ST['rows'])} dòng = entry × thuật ngữ
        │
        ▼
Tầng 2 — Phán định (đọc ngữ cảnh, chọn lọc): {fmt(ST['rows_reviewed'])} dòng
        │
        ▼
Báo cáo bằng chứng và Khuyến nghị (chỉ dựa trên Tầng 2 và số đếm Tầng 1)
```

**Tầng 1** khớp ba nguồn tín hiệu, ghi ở cột `match_types`:

| Giá trị | Ý nghĩa |
|---|---|
| `visible_word` | Từ tiếng Anh xuất hiện trong phần văn bản hiển thị |
| `concept_link` | Liên kết khái niệm, ví dụ `[subject\\|e]` |
| `variable_ref` | Biến `$game_concept_…$` |
| `display_function` | Hàm hiển thị nhãn, ví dụ `ShowEstateTypeName('nobles_estate')` |
| `key_context` | Không khớp mẫu; gắn thủ công vì entry định nghĩa/mô tả thuật ngữ |

**Tầng 2** gồm các entry định nghĩa (đọc tối đa khoảng 520 ký tự đầu) và mẫu đại diện cho từng thuật ngữ (đọc trích đoạn khoảng 170 ký tự quanh từ khóa). Mẫu được chọn tất định theo băm của key, tối đa 2 entry mỗi tệp, bỏ `location_names`. Đây **không phải** mẫu thống kê: không được suy tỷ lệ các nghĩa từ số dòng Tầng 2.

Hệ quả: “exhaustive” chỉ đúng cho **việc tìm kiếm theo các mẫu trên**, không đúng cho việc diễn giải ngữ nghĩa.

**Không suy rộng thống kê:** Tầng 2 là mẫu chọn có chủ đích (định hướng theo thuật ngữ/tệp/nghĩa), không phải mẫu xác suất hay mẫu đại diện cho toàn bộ {fmt(ST['rows'])} dòng Tầng 1. Tỷ lệ bao phủ chỉ là số dòng đã đọc chia tổng dòng Tầng 1 của thuật ngữ, không phải độ chính xác hay tỷ lệ phân bố nghĩa trong nguồn. Số nghĩa đã nhận diện là cận dưới; có thể còn nghĩa chưa thấy. Muốn suy rộng thống kê phải định nghĩa trước phương pháp chọn mẫu (xác suất/phân tầng, khung mẫu, cỡ mẫu, seed, sai số).

Loại bằng chứng: **Direct** (văn bản định nghĩa/nhãn), **Contextual** (ngữ cảnh entry), **Structural** (key, quan hệ dữ liệu), **Inference** (suy luận). Cột `confidence` đo độ chắc của việc **xếp nghĩa**. Mọi **đề xuất tiếng Việt đều là Inference** của người khảo sát, kể cả khi dòng có Direct Evidence.

**Rà soát độc lập lần hai:** chưa thực hiện (0/{fmt(ST['rows_reviewed'])} dòng). `review_status = REVIEWED` chỉ là phán định ban đầu của một người khảo sát, không phải Confirmed hay Approved. Quy trình cho 7 cụm thuật ngữ nằm trong `GLOSSARY_REVIEW_RECOMMENDATIONS.md`.

## 2. Phạm vi và phiên bản nguồn

- Commit nguồn: `{ST['source_rev']}` (commit ghi trong Source Evidence Register).
- Phiên bản 1.4.10: theo ghi nhận của tài liệu dự án; đợt này không tự xác minh được từ một metadata phiên bản.
- {ST['files_ok']}/{ST['files_total']} tệp đọc thành công; {fmt(ST['entries_total'])} entry; manifest kèm SHA-256 tại `scripts/glossary/source_manifest.csv`.
- Cột `vietnamese_reference` lấy từ `Europa Universalis V Viet hoa/` cùng commit ({ST['vi_files_matched']}/{ST['files_total']} tệp có bản tương ứng). Đây là **tham chiếu**, không phải bằng chứng nghĩa.
- `GLOSSARY_CONCORDANCE.csv`: {fmt(ST['csv_bytes'])} bytes (~{ST['csv_bytes']/1e6:.2f} MB; {ST['csv_bytes']/2**20:.2f} MiB), SHA-256 `{ST['csv_sha256']}`. Phương án phân phối: xem `GLOSSARY_EVIDENCE_REPORT.md` mục 6; PR này giữ nguyên CSV trong Git.

### Cấu trúc CSV

`term, term_scope, source_file, source_line, localization_key, english_text, vietnamese_reference, match_types, matched_forms, variables, domain, review_status, sense_id, concept, relation_note, vietnamese_proposal, evidence_type, confidence, limitation_note`

Dòng `INDEX_ONLY` để trống các cột phán định. `domain` được suy từ tên tệp/thư mục (Contextual), không từ nội dung.

## 3. Danh sách thuật ngữ đã khảo sát

Thống kê theo từng thuật ngữ: tổng dòng Tầng 1, số dòng đã rà soát ngữ nghĩa, tỷ lệ bao phủ, số nghĩa đã nhận diện, mức độ tin cậy (Cao/Trung bình), số trường hợp cần rà soát độc lập. **Cần rà soát độc lập** = số dòng đã rà soát không đạt đồng thời bằng chứng `Direct` và tin cậy `Cao` (tức là chưa phải bằng chứng định nghĩa trực tiếp, chắc chắn); 111 dòng Direct + Cao vẫn nằm trong mẫu rà soát theo cụm, không được coi là miễn kiểm tra. **Chưa có dòng nào được rà soát độc lập.**
"""]
for g, l in GROUPS:
    c.append(f"\n### {g}\n\n| Thuật ngữ | Phạm vi | Dòng Tầng 1 | Đã rà soát | Bao phủ | Số nghĩa | Tin cậy (Cao/TB) | Cần rà soát độc lập | Số tệp | Có từ hiển thị |\n|---|---|---:|---:|---:|---:|---|---:|---:|---:|\n")
    for t in l:
        cells = [t, scope_of(t), fmt(T[t]["rows"]), fmt(T[t]["reviewed"]), pct(T[t]["reviewed"], T[t]["rows"]),
                 str(T[t]["senses_identified"]), term_conf(t), fmt(T[t]["independent_review_needed"]),
                 str(T[t]["files"]), fmt(T[t]["visible_rows"])]
        c.append("| " + " | ".join(cells) + " |\n")
c.append(f"""
**Tổng:** {ST['terms_count']} thuật ngữ · {fmt(ST['rows'])} dòng Tầng 1 · {fmt(ST['rows_reviewed'])} đã rà soát ({pct(ST['rows_reviewed'], ST['rows'])}) · {ST['senses_identified']} nghĩa đã nhận diện · Tin cậy Cao {ST['review_confidence']['Cao']} / Trung bình {ST['review_confidence']['Trung bình']} · Bằng chứng Direct {ST['review_evidence']['Direct']} / Contextual {ST['review_evidence']['Contextual']} / Structural {ST['review_evidence']['Structural']} · Cần rà soát độc lập {fmt(ST['rows_independent_review_needed'])} · Đã rà soát độc lập {ST['rows_independent_reviewed']} · **TB = Trung bình; D/C/S = Direct/Contextual/Structural.**

## 4. Nhóm ngữ cảnh

| Lĩnh vực | Số dòng |
|---|---:|
""")
c += [f"| {k} | {fmt(v)} |\n" for k, v in ST["domains"].items()]
c.append("\n## 5. Bằng chứng tiêu biểu theo nghĩa\n\nMỗi nghĩa nêu một dẫn chứng; toàn bộ nằm trong CSV (`review_status = REVIEWED`).\n")
for g, l in GROUPS:
    c.append(f"\n### {g}\n")
    for t in l:
        c.append(f"\n#### {t}\n\n| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |\n|---|---|---|---|---|\n")
        for s in [s for s in SENSES if s["term"] == t]:
            ks = keys_of(t, s["sense_id"])
            if not ks: continue
            ks.sort(key=lambda a: {"Direct":0,"Structural":1,"Contextual":2}[a["evidence_type"]])
            a = next((a for a in ks if a["key"].endswith("_desc")), ks[0])
            r = ROWS.get(
                (t, a["source_file"], int(a["source_line"]), a["key"]),
                ROWS.get((t, a["key"]), {}),
            )
            c.append(f"| `{s['sense_id']}` | {s['concept']} | {s['vietnamese']} | `{a['key']}` · `{r['source_file']}` · {a['evidence_type']} | {clip(r['english_text'], 160)} |\n")
c.append("""
## 6. Các cặp khái niệm cần phân biệt

```
Quốc gia và quyền lực
  Country ─ thực thể cơ chế        Nation / State ─ từ văn xuôi (State còn nghĩa "tình trạng")
  Ruler ⊃ người đứng đầu mọi chính thể;  Monarch ─ gắn Monarchy;  King ─ tước hiệu

Ngoại giao
  Overlord ◄──► Subject ─┬─ Vassal
                         ├─ Tributary
                         └─ March, Dominion, Fiefdom, Appanage, Colonial Nation, …
  Annexation (cấp Country)   ≠   Integration (cấp Location)

Lãnh thổ
  Subcontinent ⊃ Region ⊃ Area ⊃ Province ⊃ Location
  Integration Status:  colonized | conquered | integrated | core

Dân cư
  Pop (nhóm) ≠ Population (tổng)
  Pop Type / Social Class ≠ Estate
  Estate "Commoners" (key peasants_estate) ≠ Pop Type "Peasants"

Quân sự
  Regiment ─┬─ Levy (lấy từ Pop, không hồi quân)
            ├─ Mercenary
            └─ Regular Regiment ──► Regular / Standing Army

Quản trị
  Proximity ──► Maximum Control ──► Control ──► tax base, levies
  Opinion (thích/ghét)  ≠  Trust (tin cậy)
```

| Cặp/nhóm | Bằng chứng phân biệt |
|---|---|
""")
for name, t_keys in [
 ("Ruler / Monarch", [("Ruler","office"),("Monarch","office")]), ("Subject / Vassal / Tributary", [("Subject","dependency"),("Vassal","subject_type"),("Tributary","subject_type")]),
 ("Annexation / Integration", [("Annexation","absorb_subject"),("Integration","location_status")]), ("Pop / Population", [("Pop","pop_group"),("Population","total")]),
 ("Commoners / Peasants", [("Commoners","estate"),("Peasants","pop_type")]), ("Levy / Standing Army", [("Levy","unit"),("Standing Army","permanent_force")]),
 ("Control / Proximity", [("Control","location_value"),("Proximity","mechanic")]), ("Opinion / Trust", [("Opinion","relation_score"),("Trust","relation_score")])]:
    c.append(f"| {name} | " + " — ".join(cite(t, s, 1) for t, s in t_keys) + " |\n")
c.append("""
## 7. Các trường hợp chưa đủ bằng chứng

| Mục | Thiếu gì |
|---|---|
| Faith và Religion | Faith không có `_desc` riêng; quan hệ alias là suy luận, cần dữ liệu concept (không nằm trong localization). |
| Nation | Có nhãn, không có mô tả. |
| Personal Union | Không có `_desc` riêng; cơ chế kế vị chưa đối chiếu với script game. |
| Authority, Power | Mẫu quá nhỏ so với số lần xuất hiện; có thể còn nghĩa hoặc chỉ số chưa thấy. |
| Domain “Khác / Chưa xác định” | Tên tệp không đủ để phân lĩnh vực; cần đọc từng entry. |
| Cơ chế số học | Localization không xác nhận công thức; cần tệp script của game (ngoài phạm vi). |
""")
c.append(f"""
## 8. Mô hình đa nghĩa (tóm tắt)

Chi tiết đầy đủ và đối chiếu `EU5VH-DATA-001`: xem `GLOSSARY_SEMANTIC_MODEL.md`.

- **Lexeme ≠ Concept.** `State` (Lexeme, mặt chữ tiếng Anh) không phải một khái niệm; nó hiện thực nhiều Sense/Concept khác nhau: `polity`, `apparatus`, `condition`, `compound`.
- **Một Lexeme có nhiều Sense/Concept.** Mỗi Sense có một Term tiếng Việt riêng (`senses.tsv`), được đề xuất theo ngữ cảnh; các bản dịch vẫn là Draft/Inference, chưa Approved.
- **TermBinding** gắn một đoạn/entry với Concept + Term kèm điều kiện ngữ cảnh (key, `match_types`, domain, câu chữ xung quanh); trạng thái ban đầu là Suggested/initial, chỉ Confirmed sau quy trình rà soát độc lập, và không tự động Approved.
- **Approved chỉ áp dụng cho một đơn vị thuật ngữ/nghĩa cụ thể** (Concept + locale + dạng từ, gắn revision nguồn cụ thể), không áp dụng cho toàn bộ Lexeme và không tự động lan sang nghĩa khác. Hiện **0 thuật ngữ Approved**.

Các Lexeme có nhiều nghĩa đã nhận diện ở Tầng 2 ({len(MULTI)}/{ST['terms_count']} thuật ngữ; số nghĩa là số sense đã nhận diện, không phải tổng số nghĩa tồn tại):

| Lexeme | Số nghĩa | Nghĩa (số dòng Tầng 2) |
|---|---:|---|
""")
c += [f"| {t} | {len(T[t]['senses'])} | " + ", ".join(f"`{k}` ({n})" for k, n in sorted(T[t]['senses'].items(), key=lambda x: -x[1])) + " |\n" for t in MULTI]
c.append(f"""
## 9. Rà soát độc lập lần hai theo cụm

Chưa thực hiện: **{ST['rows_independent_reviewed']}/{fmt(ST['rows_reviewed'])}** dòng đã được rà soát độc lập; **{fmt(ST['rows_independent_review_needed'])}** dòng cần rà soát độc lập theo tiêu chí ưu tiên. Bảy cụm được đề xuất trong `GLOSSARY_REVIEW_RECOMMENDATIONS.md` (quy trình, biểu mẫu, thứ tự ưu tiên, câu hỏi trọng tâm):

| Cụm | Đã rà soát ban đầu | Cần rà soát độc lập | Đã rà soát độc lập |
|---|---:|---:|---:|
""")
for name, ts in CLUSTERS:
    s = cluster_summary(ts)
    c.append(f"| {name} | {fmt(s['reviewed'])} | {fmt(s['independent'])} | 0 |\n")

c.append("""
## 10. Tái liệu liên quan

- `GLOSSARY_SEMANTIC_MODEL.md` — mô hình đa nghĩa và đối chiếu `EU5VH-DATA-001` (DRAFT).
- `GLOSSARY_EVIDENCE_REPORT.md` — báo cáo tổng hợp, thống kê theo thuật ngữ, phân phối CSV, quyết định cần Project Owner.
- `GLOSSARY_REVIEW_RECOMMENDATIONS.md` — khuyến nghị thuật ngữ và quy trình rà soát độc lập theo 7 cụm.
""")
(OUT / "GLOSSARY_CONCORDANCE.md").write_text("".join(c), encoding="utf-8")
# ---------------------------------------------------------------- evidence report
V = ST["vi_check"]
def vi(t, w): return f"{fmt(V[t]['contains'][w])}/{fmt(V[t]['translated_entries'])}"
e = [f"# EU5VH — Glossary Evidence Report (Pass 2)\n\n{HEAD}",
f"""## 1. Số liệu tổng hợp

| Chỉ tiêu | Giá trị |
|---|---:|
| Tệp nguồn trong phạm vi | {ST['files_total']} |
| Đọc thành công / thất bại | {ST['files_ok']} / {len(ST['failed'])} |
| Entry đã phân tích | {fmt(ST['entries_total'])} |
| Dòng không phân tích được | {len(ST['unparsed_lines'])} |
| Key trùng giữa các tệp | {ST['duplicate_keys']} |
| Entry liên quan (ít nhất một thuật ngữ) | {fmt(ST['entries_matched'])} |
| Thuật ngữ khảo sát | {ST['terms_count']} |
| Nghĩa định nghĩa trong `senses.tsv` | {ST['senses_defined']} |
| Nghĩa đã nhận diện qua dòng đã rà soát | {ST['senses_identified']} |
| Dòng concordance (entry × thuật ngữ) | {fmt(ST['rows'])} |
| Dòng đã rà soát ngữ nghĩa | {fmt(ST['rows_reviewed'])} ({ST['rows_reviewed']/ST['rows']*100:.1f}%) |
| — Tin cậy Cao / Trung bình | {ST['review_confidence']['Cao']} / {ST['review_confidence']['Trung bình']} |
| — Bằng chứng Direct / Contextual / Structural | {ST['review_evidence']['Direct']} / {ST['review_evidence']['Contextual']} / {ST['review_evidence']['Structural']} |
| Dòng cần rà soát độc lập (ưu tiên) | {fmt(ST['rows_independent_review_needed'])} |
| Dòng đã rà soát độc lập | {ST['rows_independent_reviewed']} |
| Kích thước `GLOSSARY_CONCORDANCE.csv` | {fmt(ST['csv_bytes'])} bytes (~{ST['csv_bytes']/1e6:.2f} MB; {ST['csv_bytes']/2**20:.2f} MiB) |

**Khung mẫu — không suy rộng thống kê:** Tầng 2 là mẫu **chọn có chủ đích** (định nghĩa/label và mẫu đại diện theo băm key, tối đa 2 entry/tệp, bỏ `location_names`), không phải mẫu xác suất hay mẫu đại diện cho toàn bộ {fmt(ST['rows'])} dòng Tầng 1. Tỷ lệ bao phủ theo từng thuật ngữ chỉ cho biết phần trăm dòng Tầng 1 đã đọc ngữ nghĩa; **không** phải độ chính xác, không phải tỷ lệ phân bố nghĩa trong nguồn và không được dùng để suy rộng cho nguồn đầy đủ. Số nghĩa đã nhận diện là cận dưới. Muốn kết luận thống kê phải có phương pháp chọn mẫu xác suất/phân tầng được định nghĩa trước (khung mẫu, đơn vị lấy mẫu, cỡ mẫu, seed, trọng số, sai số) hoặc rà soát toàn bộ.

**Định nghĩa “cần rà soát độc lập”:** dòng đã rà soát chưa đạt đồng thời `evidence_type = Direct` và `confidence = Cao` (tức dựa vào ngữ cảnh/cấu trúc hoặc có tin cậy Trung bình). Có {fmt(ST['rows_independent_review_needed'])}/{fmt(ST['rows_reviewed'])} dòng như vậy; {ST['rows_high_confidence_direct']} dòng Direct + Cao vẫn thuộc mẫu rà soát theo cụm, không được miễn kiểm tra. Toàn bộ 741 phán định ban đầu đều do một người khảo sát và **chưa có dòng nào được rà soát độc lập**.

## 2. Thống kê theo thuật ngữ

Đủ {ST['terms_count']} thuật ngữ, theo thứ tự nhóm. `TB` = Trung bình; `D/C/S` = Direct/Contextual/Structural. Cột “Cần rà soát độc lập” theo định nghĩa ở mục 1.

| Nhóm | Thuật ngữ | Dòng T1 | Đã rà soát | Bao phủ | Số nghĩa | Tin cậy (Cao/TB) | Bằng chứng (D/C/S) | Cần rà soát độc lập |
|---|---|---:|---:|---:|---:|---|---|---:|
"""]
for g, l in GROUPS:
    for t in l:
        e.append(f"| {g} | {t} | {fmt(T[t]['rows'])} | {fmt(T[t]['reviewed'])} | {pct(T[t]['reviewed'], T[t]['rows'])} | {T[t]['senses_identified']} | {term_conf(t)} | {term_ev(t)} | {fmt(T[t]['independent_review_needed'])} |\n")
e.append(f"| **Tổng** | **{ST['terms_count']} thuật ngữ** | **{fmt(ST['rows'])}** | **{fmt(ST['rows_reviewed'])}** | **{pct(ST['rows_reviewed'], ST['rows'])}** | **{ST['senses_identified']}** | **{ST['review_confidence']['Cao']} / {ST['review_confidence']['Trung bình']}** | **{ST['review_evidence']['Direct']} / {ST['review_evidence']['Contextual']} / {ST['review_evidence']['Structural']}** | **{fmt(ST['rows_independent_review_needed'])}** |\n")

e.append(f"""
## 3. Phân bố theo lĩnh vực

| Lĩnh vực (suy theo tên tệp) | Dòng | Tỷ lệ |
|---|---:|---:|
""")
e += [f"| {k} | {fmt(v)} | {v/ST['rows']*100:.1f}% |\n" for k, v in ST["domains"].items()]

e.append("""
## 4. Phát hiện chính

### 4.1. Đính chính Pass 1 (tệp cũ không bị sửa)

| Pass 1 / Glossary v0.3 ghi | Bằng chứng trong nguồn |
|---|---|
| Vassal, Tributary chưa được xác lập | Là Subject Type có nhãn và mô tả: `vassal_desc`, `tributary_desc` trong `subject_interactions_l_english.yml` |
| Overlord chưa có mục | `game_concept_overlord_desc` |
| Control, Proximity, Opinion, Core, Regiment chờ bằng chứng | Đều có `game_concept_*_desc` |
| Industry: chưa rõ có phải hệ thống | `game_concept_industry_promotion_desc` trong `industry_types_l_english.yml` |
| Standing Army chỉ xuất hiện mô tả trong Manpower | Còn được xác định trong `game_concept_regular_regiment_desc` |
| Pop Type | Nhãn hiển thị là “Social Class” (`game_concept_pop_type`) |

### 4.2. Bản Việt hiện có không dùng được làm chuẩn thuật ngữ

Một số nhãn khái niệm (xem cột `vietnamese_reference`):

| Key | Tiếng Anh | Bản hiện có |
|---|---|---|
""" + "".join(f"| `{k}` | {ROWS[t,k]['english_text']} | {ROWS[t,k]['vietnamese_reference']} |\n" for t, k in [
    ("Ruler","game_concept_ruler"),("Pop","game_concept_pop"),("Estate","game_concept_estate"),("Faith","game_concept_faith"),("Levy","game_concept_levy"),("Tributary","tributary"),("Control","game_concept_control")]) + f"""
Đồng xuất hiện trên các entry đã dịch (chỉ là tín hiệu; không căn chỉnh từ):

| Hiện tượng | Số entry chứa / số entry đã dịch có từ tiếng Anh |
|---|---|
| “Region” → chứa “khu vực” (trùng với đề xuất cho Area) | {vi('Region','khu vực')} |
| “Area” → chứa “khu vực” | {vi('Area','khu vực')} |
| “Levy” → chứa “thuế” | {vi('Levy','thuế')} |
| “Tributary” → chứa “nhánh sông” | {vi('Tributary','nhánh sông')} |
| “Tributary” → chứa “chư hầu” (trùng Vassal) | {vi('Tributary','chư hầu')} |
| “Power” → chứa “nguồn điện” | {vi('Power','nguồn điện')} |
| “Annex…” → chứa “phụ lục” | {vi('Annexation','phụ lục')} |
| “Ruler” → chứa “thước” | {vi('Ruler','thước')} |
| “Pop” → chứa “nhạc pop” | {vi('Pop','nhạc pop')} |

**Nguyên nhân gốc (giả thuyết, chưa xác minh quy trình dịch):** chuỗi ngắn được dịch máy tách rời khỏi ngữ cảnh, không có glossary ràng buộc. Nếu đúng, việc sửa từng chuỗi sẽ tái phát; cần glossary có nghĩa theo ngữ cảnh và Validator kiểm tra thuật ngữ cấm.

### 4.3. Thuật ngữ có nhiều ngữ cảnh

| Thuật ngữ | Số nghĩa đã thấy | Nghĩa (số dòng Tầng 2) |
|---|---:|---|
""" + "".join(f"| {t} | {len(v['senses'])} | " + ", ".join(f"`{k}` ({n})" for k, n in sorted(v['senses'].items(), key=lambda x: -x[1])) + " |\n"
              for t, v in sorted(T.items(), key=lambda x: -len(x[1]['senses'])) if len(v['senses']) > 1) + """
### 4.4. Thuật ngữ dễ bị nhầm lẫn

| Rủi ro | Mức | Lý do |
|---|---|---|
| Area / Region | Cao | Hai cấp bản đồ; bản hiện có dùng chung “khu vực” |
| Vassal / Tributary / Subject | Cao | Bản hiện có dùng “chư hầu” cho cả hai loại và “chủ thể/thần dân” cho Subject |
| Annexation / Integration | Cao | Văn xuôi dùng “integration” cho việc sáp nhập (`diplomatic_annex.1.desc`) |
| Nobility / Noble / Clergy / Cleric | Trung bình | Estate và Pop Type có thể ra cùng một từ tiếng Việt |
| Control (chỉ số) / controlled (chiếm giữ) | Cao | Cùng từ, hai khái niệm trên cùng Location |
| Power | Cao | Gồm cả “Great Power” là một quốc gia |
| Personal Union / Alliance | Trung bình | “Liên minh” dễ bị hiểu là Alliance |

### 4.5. Khoảng trống bằng chứng

- Chưa khảo sát như thuật ngữ độc lập: Union, Alliance, March, Dominion, Fiefdom, Appanage, Republic, Theocracy, Manpower, Colonized, Conquered, Culture, Dynasty. Đề xuất đưa vào Pass 3.
- Chưa đối chiếu tệp script/định nghĩa của game; kết luận cơ chế chỉ dựa trên localization.
- Chưa có kiểm chứng trong game (ảnh chụp UI, độ dài nhãn).
- Chưa có rà soát độc lập cho bất kỳ phán định nào; mẫu Tầng 2 không đại diện thống kê.
""")
csv_bytes = fmt(ST["csv_bytes"])
csv_mb = ST["csv_bytes"] / 1e6
csv_mib = ST["csv_bytes"] / 2**20
rows_fmt = fmt(ST["rows"])
csv_sha = ST["csv_sha256"]
gz_bytes = fmt(ST["csv_gzip_bytes"])
gz_mb = ST["csv_gzip_bytes"] / 1e6
gz_ratio = ST["csv_gzip_bytes"] / ST["csv_bytes"] * 100
gz_sha = ST["csv_gzip_sha256"]
reviewed_fmt = fmt(ST["rows_reviewed"])
indep_fmt = fmt(ST["rows_independent_review_needed"])
e.append(f"""
## 5. Mô hình đa nghĩa và mức tương thích EU5VH-DATA-001

Chi tiết: `GLOSSARY_SEMANTIC_MODEL.md`. Tóm tắt mô hình:

- **Lexeme** (mặt chữ tiếng Anh, ví dụ `State`) **≠ Concept** (nghĩa cơ chế/lịch sử). Một Lexeme có nhiều **Sense**, mỗi Sense gắn một Concept; mỗi Sense có **Term tiếng Việt riêng** (đề xuất Draft/Inference).
- **TermBinding** gắn một occurrence/span bản dịch với Concept + Term kèm điều kiện ngữ cảnh (key, loại tín hiệu khớp, domain, câu chữ/ngữ cảnh xung quanh, bằng chứng); trạng thái Suggested → Confirmed/Rejected theo quy trình. **Approved** chỉ áp dụng cho đơn vị thuật ngữ/nghĩa cụ thể (Concept + locale + dạng từ gắn revision), **không** áp dụng cho toàn Lexeme và không tự động lan sang nghĩa khác. Hiện **0 thuật ngữ Approved**.

| Khía cạnh | EU5VH-DATA-001 v0.4 (PR #5, DRAFT) | Pass 2 hiện tại | Mức tương thích / khoảng trống |
|---|---|---|---|
| Concept, Term | Concept có `concept_id`/định nghĩa; Term gắn `concept_id`, locale, preferred/alternative/forbidden forms, `usage_rule`, status | `senses.tsv` mô tả Concept bằng văn xuôi; `vietnamese` là một đề xuất cho mỗi sense | Tương thích khái niệm cao; chưa có `concept_id`/`term_id` ổn định, alternatives/forbidden chưa có cấu trúc riêng |
| Lexeme / Sense | Không có entity Lexeme/Sense tường minh; cảnh báo một mặt chữ có thể ứng nhiều Concept | `term` (nhãn Lexeme) + `sense_id` + `concept` + `vietnamese` | Một phần: cần thống nhất Lexeme/Sense là entity chính thức hay khóa phân tích; chưa sửa DATA-001 |
| TermBinding | Gắn translation revision/span với Concept + Term; trạng thái Suggested/Confirmed/Rejected | `annotations.tsv` phân loại entry nguồn; chưa có TranslationRevision/span đích | Tương thích nguyên tắc; thiếu trường điều kiện ngữ cảnh/evidence refs tường minh; Pass 2 chưa tạo TermBinding record |
| EvidenceRecord | Có loại bằng chứng, locator, hash, confidence, trạng thái Observed/Inferred/Unverified | `evidence_type` Direct/Contextual/Structural + `confidence` Cao/Trung bình + note | Tương thích một phần; cần map sang EvidenceRecord và bổ sung người thu thập/thời điểm/hash khi triển khai |
| ReviewDecision / Approval | Quyết định trên artifact revision cụ thể; Approve/Request Changes/Reject/Defer | `review_status = REVIEWED` là phán định ban đầu một người; 0 rà soát độc lập; 0 Approved | Thiếu reviewer/rationale/timestamp; cần quy trình độc lập; quy tắc phê duyệt theo term/sense phải ghi rõ, không kế thừa Lexeme |
| Status model | Term Draft/Pending/Approved/Deprecated; Evidence Observed/Inferred/Unverified; Binding Suggested/Confirmed/Rejected | Tài liệu Draft — Not Approved; status Foundation v0.3 giữ nguyên | Tương thích về tinh thần; cần bảng map từ vựng trạng thái khi triển khai; không tự thay đổi status |
| Nguồn/revision/trùng key | Yêu cầu source revision bất biến, xử lý occurrence/duplicate cẩn trọng; loader behavior chưa rõ | Khóa commit `f00d85d3c54c3f138d0034020319c7b53dc58815`; 584 tệp; 0 key trùng; 253.404 entry | Tương thích; Pass 2 là chỉ mục phân tích phái sinh, không thay thế FileSnapshot/SourceStringRevision; “0 key trùng” chỉ là quan sát trên snapshot này |
| Xuất/phân phối | ExportPolicy/ExportManifest hợp lệ hóa, Generated ≠ Validated ≠ Released | CSV phân tích ~36 MB trong Git; chưa có ExportManifest | Không phải export localization; quyết định phân phối CSV nên ghi hash/manifest và tách khỏi phê duyệt nội dung |

**Kết luận tương thích:** tương thích **khái niệm ở mức cao**, **cơ học ở mức một phần** (Pass 2 chưa tạo record/id theo DATA-001). Không cần và không thực hiện sửa `EU5VH-DATA-001` v0.4/PR #5; các khoảng trống (Lexeme/Sense, trường ngữ cảnh cho TermBinding, quy tắc phê duyệt theo sense, map trạng thái) được nêu để Project Owner quyết định ở mục 9.

## 6. Phân phối dữ liệu `GLOSSARY_CONCORDANCE.csv` (~36 MB)

### 6.1. Kích thước, định danh và tái lập

- `GLOSSARY_CONCORDANCE.csv`: **{csv_bytes}** bytes = **{csv_mb:.2f} MB** ({csv_mib:.2f} MiB), {rows_fmt} dòng dữ liệu (entry × thuật ngữ), UTF-8, xuống dòng LF; SHA-256 `{csv_sha}`.
- Nén gzip tái lập (`gzip.compress(..., mtime=0, compresslevel=9)` trong môi trường hiện tại): **{gz_bytes}** bytes (~{gz_mb:.2f} MB), tỷ lệ **{gz_ratio:.1f}%** so với CSV; SHA-256 `{gz_sha}`. Lưu ý: nội dung nén có thể khác giữa các phiên bản zlib; bản CSV UTF-8/LF là nguồn chuẩn, còn gzip chỉ là dạng phân phối.
- Tái lập: chạy lại `build_concordance.py` từ commit nguồn cố định + `senses.tsv` + `annotations.tsv` cho ra cùng CSV (SHA-256 ở trên). Ảnh hưởng kích thước repo: CSV là tệp lớn nhất trong PR #6; các TSV/script/manifest chỉ chiếm vài trăm KB.

### 6.2. Đánh giá 4 phương án

| Phương án | Cách làm | Lợi ích | Rủi ro / chi phí | Đánh giá hiện tại |
|---|---|---|---|---|
| **A. Giữ CSV trong Git (nguyên trạng PR #6)** | Track `GLOSSARY_CONCORDANCE.csv` ({csv_mb:.2f} MB) trực tiếp | Truy cập tức thì sau clone; không cần build; `verify.py` kiểm tra trực tiếp; text diff được | Mỗi lần cập nhật thêm ~{csv_mb:.0f} MB (pack có thể giảm nhưng vẫn lớn); diff/PR review cồng kềnh; repo phình theo lịch sử | **Giữ ở PR này** vì chưa có phương án thay thế được Project Owner chấp thuận; tuyệt đối không xóa trước khi bảo đảm tái lập/truy xuất |
| **B. Xuất CSV nén tái lập trong Git** | Track `GLOSSARY_CONCORDANCE.csv.gz` (~{gz_mb:.2f} MB, ~{gz_ratio:.0f}% kích thước CSV) + script sinh lại CSV | Giảm ~{100-gz_ratio:.0f}% dung lượng Git; vẫn một artifact trong repo; hash kiểm tra được; giảm nguy cơ clone chậm | Blob nhị phân khó diff/review trong PR; gzip không đảm bảo byte-identical giữa các zlib; vẫn chiếm dung lượng lịch sử mỗi lần cập nhật | Phương án trung gian nếu bắt buộc lưu trong Git; không thay thế việc kiểm chứng tái lập |
| **C. Chỉ lưu script + TSV + manifest; sinh CSV khi cần** | Git giữ `build_concordance.py`, `render_docs.py`, `verify.py`, `senses.tsv`, `annotations.tsv`, `source_manifest.csv`, `stats.json`; CSV không track | Repo nhỏ nhất (TSV/script vài trăm KB); một nguồn sự thật cho phán định thủ công; CSV luôn dẫn xuất, tránh lệch; người dùng tự tái lập theo hash | Cần git truy cập commit nguồn cố định + Python; mỗi lần đọc phải build; người không kỹ thuật khó truy cập trực tiếp; cần tài liệu và môi trường tái lập; chưa chứng minh đủ với mọi môi trường | **Mục tiêu dài hạn (nguồn sự thật)** kết hợp D; chỉ chuyển sau khi kiểm chứng tái lập và có quyết định riêng |
| **D. Phân phối CSV như artifact riêng** | Đăng CSV (hoặc `.csv.gz` ~{gz_mb:.2f} MB) làm release asset/artifact kèm manifest SHA-256, runtime/commit | Repo Git gọn; người dùng/CI tải trực tiếp không cần clone; có thể nén; tách vòng đời artifact khỏi PR | Cần hạ tầng/hosting và quyền truy cập (repo private); dễ trôi phiên bản nếu không khóa commit + hash; quản lý link/tồn kho; không tự động đồng bộ với Git | **Mục tiêu dài hạn (kênh phân phối)** kết hợp C; ghi rõ commit nguồn, phiên bản script và SHA-256 |

**Khuyến nghị:** (1) Trong PR #6 hiện tại, **giữ nguyên CSV trong Git (A)**, không xóa, không đổi sang `.gz`, không đổi quy trình phân phối. (2) Đề xuất Project Owner chấp thuận lộ trình **C + D**: TSV/script/manifest là nguồn sự thật trong Git, CSV được build tái lập; người dùng nhận artifact nén qua kênh riêng có manifest SHA-256 và commit nguồn. (3) Nếu muốn giảm dung lượng Git ngay mà vẫn giữ trong repo, cân nhắc **B** như bước trung gian. (4) Mọi thay đổi xóa/ngừng track CSV phải thực hiện trong thay đổi riêng, sau khi đã chứng minh tái lập byte-identical (hoặc chấp thuận khác biệt có kiểm soát), ghi nhận quyết định của Project Owner/ReviewDecision và không làm mất khả năng truy xuất; **không làm trong PR này**.

## 7. Rà soát độc lập lần hai theo cụm

Chưa thực hiện bất kỳ dòng nào (**0/{reviewed_fmt}**); toàn bộ {reviewed_fmt} dòng đã rà soát là phán định ban đầu của một người khảo sát. Quy trình, biểu mẫu, thứ tự ưu tiên và câu hỏi trọng tâm cho từng cụm nằm trong `GLOSSARY_REVIEW_RECOMMENDATIONS.md` (mục “Quy trình rà soát độc lập lần hai theo cụm”). Tóm tắt quy mô 7 cụm:

| Cụm rà soát | Dòng Tầng 1 | Đã rà soát | Bao phủ | Nghĩa | Tin cậy Cao/TB | Cần rà soát độc lập | Đã rà soát độc lập |
|---|---:|---:|---:|---:|---|---:|---:|
""")
for name, ts in CLUSTERS:
    s = cluster_summary(ts)
    e.append(f"| {name} | {fmt(s['rows'])} | {fmt(s['reviewed'])} | {pct(s['reviewed'], s['rows'])} | {s['senses']} | {s['cao']}/{s['tb']} | {fmt(s['independent'])} | 0 |\n")

e.append(f"""
**Phân biệt với phán định ban đầu:** phán định ban đầu (`annotations.tsv`, `review_status = REVIEWED`) xác định sense/evidence/confidence sơ bộ và **không bị ghi đè**. Kết quả rà soát độc lập sẽ ghi ở sổ riêng, nêu rõ người rà soát, sense độc lập, kết quả Confirm/Request Changes/Reject/Defer, lý do và bằng chứng; bất đồng chuyển Project Owner. Kể cả khi đồng thuận, kết quả độc lập chỉ đề xuất Confirmed TermBinding mà **không tự động Approved** thuật ngữ; việc phê duyệt thuật ngữ là quyết định khác theo từng term/sense.

## 8. Thay đổi, vấn đề đã giải quyết và vấn đề Pending

### 8.1. Thay đổi trong đợt cập nhật PR #6 (vẫn DRAFT — NOT APPROVED)

- Bổ sung `scripts/glossary/build_concordance.py`: tính thống kê theo từng thuật ngữ (bao phủ, số nghĩa, tin cậy Cao/Trung bình, bằng chứng Direct/Contextual/Structural, số dòng cần rà soát độc lập), thống kê tổng và kích thước/SHA-256 của CSV + gzip tái lập; giữ nguyên schema và nội dung CSV.
- Bổ sung `scripts/glossary/render_docs.py` và tài liệu mới `documentation/glossary/GLOSSARY_SEMANTIC_MODEL.md`: mô hình đa nghĩa (Lexeme ≠ Concept, nhiều Sense, Term tiếng Việt riêng cho từng Sense, TermBinding theo ngữ cảnh, phạm vi Approved); đối chiếu `EU5VH-DATA-001` v0.4; cập nhật thống kê theo thuật ngữ, mục phân phối CSV, thay đổi/đã giải quyết/Pending, quyết định cần Project Owner vào báo cáo; bổ sung quy trình rà soát độc lập theo 7 cụm và câu hỏi trọng tâm vào khuyến nghị.
- Cập nhật `scripts/glossary/verify.py`, `scripts/glossary/README.md` và `scripts/glossary/stats.json`; giữ nguyên `senses.tsv`, `annotations.tsv`, `source_manifest.csv`, CSV và toàn bộ nội dung phán định ban đầu.
- **Không** sửa `.yml`, **không** sửa Glossary Foundation v0.3 (schema/changelog/register/queue/policy), **không** đổi trạng thái Approved (vẫn 0), **không** sửa PR #3 hoặc PR #5, **không** merge PR #6.

### 8.2. Vấn đề đã giải quyết trong phạm vi báo cáo

- Làm rõ mô hình đa nghĩa và phạm vi phê duyệt: Lexeme ≠ Concept; Sense/Concept/Term tiếng Việt riêng; TermBinding có điều kiện ngữ cảnh; Approved không lan theo Lexeme.
- Đối chiếu Pass 2 với `EU5VH-DATA-001` v0.4: tương thích khái niệm cao, chỉ ra khoảng trống cơ học và phương án xử lý mà không sửa DATA-001.
- Đánh giá 4 phương án phân phối CSV ~36 MB kèm kích thước/hash/tái lập; khuyến nghị giữ CSV ở PR này và lộ trình C+D cho tương lai.
- Bổ sung thống kê per-term đầy đủ 46 thuật ngữ (dòng Tầng 1, đã rà soát, bao phủ, nghĩa, tin cậy, cần rà soát độc lập) kèm cảnh báo mẫu không đại diện thống kê.
- Đề xuất quy trình rà soát độc lập lần hai cho đúng 7 cụm, phân biệt phán định ban đầu với kết quả rà soát độc lập, có biểu mẫu và tiêu chí hoàn tất.

### 8.3. Vấn đề Pending

- **Chưa rà soát độc lập:** 0/{reviewed_fmt} dòng; {indep_fmt} dòng ưu tiên chưa có người thứ hai kiểm tra; chưa có thống kê đồng thuận giữa hai người.
- **Chưa phê duyệt:** 0 thuật ngữ Approved; mọi đề xuất tiếng Việt là Draft/Inference; không tự thay đổi thuật ngữ theo quyết định sơ bộ nào.
- **Phân phối CSV:** quyết định giữ/xóa/chuyển artifact chưa có; PR giữ nguyên CSV trong Git; chưa có ExportManifest/ReviewDecision cho việc phân phối.
- **DATA-001/schema:** khoảng trống Lexeme/Sense, trường điều kiện ngữ cảnh cho TermBinding, quy tắc approval theo term/sense, map status chưa được quyết định; Glossary Schema v0.3 chưa cập nhật mô hình đa nghĩa (không được sửa trong PR này).
- **Bằng chứng:** chưa đối chiếu script/định nghĩa game, chưa kiểm chứng UI/độ dài nhãn, chưa xác minh độc lập phiên bản 1.4.10; nhiều thuật ngữ còn khoảng trống (xem 4.5); mẫu Tầng 2 không đại diện thống kê; số nghĩa là cận dưới.
- **Công việc tiếp theo:** Pass 3 cho các thuật ngữ chưa khảo sát; thống nhất quy trình cập nhật glossary/validator sau khi có quyết định Project Owner.

## 9. Đề xuất cần Project Owner quyết định

1. **Mô hình đa nghĩa:** chấp thuận mô hình Lexeme ≠ Concept; một Lexeme có nhiều Sense/Concept; mỗi Sense có Term tiếng Việt riêng; TermBinding theo điều kiện ngữ cảnh; Approved chỉ theo term/sense cụ thể, không kế thừa cho toàn Lexeme.
2. **Đối chiếu EU5VH-DATA-001:** xác nhận cách xử lý các khoảng trống (Lexeme/Sense là entity chính thức hay khóa phân tích; bổ sung trường ngữ cảnh/evidence cho TermBinding; quy tắc approval; map trạng thái) — có yêu cầu sửa đổi DATA-001/PR #5 trong đợt riêng hay không; PR này không sửa.
3. **Phân phối CSV ~36 MB:** giữ trong Git ở PR hiện tại; có chấp thuận lộ trình C+D (script/TSV + artifact nén riêng có hash) hoặc B (nén trong Git) hay không; điều kiện nào cho phép ngừng track CSV (phải có kiểm chứng tái lập + ReviewDecision).
4. **Rà soát độc lập:** phê duyệt quy trình cho 7 cụm, chỉ định người rà soát độc lập, thứ tự ưu tiên, phạm vi (chỉ dòng ưu tiên hay mở rộng mẫu), và có yêu cầu phương pháp chọn mẫu xác suất/phân tầng cho mục tiêu thống kê hay không.
5. **Quyết định thuật ngữ đang chờ** (chưa thay đổi gì): Commoners (Bình dân / Thường dân / Thứ dân); Overlord (Tông chủ / Chủ quốc / Bá chủ); Personal Union (Liên hiệp cá nhân hay giữ Liên minh cá nhân); Opinion (Thiện cảm); Clergy/Cleric (Tăng lữ / Giáo sĩ); Proximity (Độ tiếp cận / Độ gần / Độ liên thông); Regiment (Trung đoàn hay từ khác); bản Việt hiện có có dùng làm chuẩn tham khảo hay mở đợt rà soát riêng.
6. **Pass 3:** phê duyệt danh sách thuật ngữ cần khảo sát thêm (Union, Alliance, March, Dominion, Fiefdom, Appanage, Republic, Theocracy, Manpower, Colonized, Conquered, Culture, Dynasty…).

## 10. Giới hạn của phương pháp

1. Khớp mẫu tiếng Anh: có thể bỏ sót đại từ, từ đồng nghĩa (ví dụ “liege”, “suzerain”) và hàm hiển thị chưa liệt kê (ví dụ `GetCountryRankName`).
2. Khớp dư: nghĩa thông thường và tên riêng vẫn nằm trong chỉ mục; `INDEX_ONLY` không được hiểu là đúng khái niệm.
3. Tầng 2 rất nhỏ so với Tầng 1; nghĩa hiếm có thể chưa được thấy; số nghĩa đã nhận diện là cận dưới.
4. Một người khảo sát; phán định chưa được người thứ hai kiểm tra; chưa có thống kê đồng thuận giữa các người rà soát.
5. Lĩnh vực suy theo tên tệp; tỷ lệ “Khác” cao.
6. Tầng 2 không phải mẫu thống kê đại diện/xác suất; tỷ lệ bao phủ không suy rộng được cho toàn bộ nguồn; `confidence` là thang mức độ chủ quan Cao/Trung bình, không phải xác suất.
7. Phân loại sense và TermBinding mới ở mức tài liệu/CSV; chưa có ID ổn định, record hay migration theo EU5VH-DATA-001.
8. Phiên bản 1.4.10 theo ghi nhận dự án, chưa tự xác minh từ metadata phiên bản; chưa kiểm chứng cơ chế bằng script game hay UI trong game.

## 11. Tái lập

```bash
python3 -I scripts/glossary/build_concordance.py
python3 -I scripts/glossary/render_docs.py
python3 -I scripts/glossary/verify.py
```
""")
(OUT / "GLOSSARY_EVIDENCE_REPORT.md").write_text("".join(e), encoding="utf-8")

# ---------------------------------------------------------------- recommendations
K, A_, S_, L_, P_ = "Giữ", "Điều chỉnh", "Tách", "Liên kết", "Giữ Pending"
REC = {
 "Country":(K,"Quốc gia","Định nghĩa trực tiếp; gồm cả loại không lãnh thổ."),
 "Nation":(L_,"Quốc gia / Dân tộc theo ngữ cảnh","Liên kết Country; chưa đủ bằng chứng là khái niệm riêng. Pending."),
 "State":(S_,"Nhà nước (bộ máy, thực thể); Tình trạng (nghĩa thường)","Không tạo một bản dịch duy nhất. Pending."),
 "Ruler":(K,"Người cai trị","Áp dụng cho mọi chính thể."),
 "Monarch":(K,"Quân vương","Không thay bằng “Vua”, vốn dành cho tước hiệu King."),
 "Monarchy":(S_,"Chế độ quân chủ; Nền quân chủ / Vương triều","Loại chính thể khác thực thể lịch sử."),
 "King":(A_,"Vua (thêm mục mới)","Tước hiệu, không phải khái niệm cơ chế."),
 "Subject":(S_,"Quốc gia phụ thuộc (khái niệm); Thần dân; Chủ đề","Giữ đề xuất hiện tại cho nghĩa ngoại giao. Lưu ý: Tusi, Fiefdom mang tính chức vị/tước phong."),
 "Vassal":(A_,"Chư hầu","Chuyển từ Pending sang Draft: đã có định nghĩa Subject Type."),
 "Tributary":(S_,"Nước triều cống; (thuộc) triều cống; Phụ lưu","Chuyển từ Pending sang Draft; cấm dịch là “chư hầu”."),
 "Overlord":(A_,"Tông chủ (thêm mục mới)","Đối ứng với mọi Subject. Phương án khác: “Chủ quốc” (rõ là quốc gia nhưng ít dùng), “Bá chủ” (lệch sang hegemon)."),
 "Personal Union":(A_,"Liên hiệp cá nhân","Đổi từ “Liên minh cá nhân” để tách khỏi Alliance. Vẫn Pending."),
 "Annexation":(K,"Sáp nhập","“Thôn tính” chỉ cho văn xuôi mang sắc thái cưỡng chiếm."),
 "Integration":(S_,"Hợp nhất (trạng thái Location); Sáp nhập (văn xuôi annex); Hội nhập / Tích hợp (nghĩa thường)","Giữ “Hợp nhất” cho cơ chế."),
 "Location":(K,"Địa điểm","Không xen “vị trí”, “khu vực” khi chỉ đơn vị bản đồ."),
 "Province":(K,"Tỉnh","Đơn vị bản đồ theo chủ sở hữu."),
 "Area":(K,"Khu vực","Chỉ dùng từ này cho cấp Area."),
 "Region":(K,"Vùng","Cấm “khu vực” cho cấp Region."),
 "Core":(S_,"Lãnh thổ cốt lõi; Nòng cốt","Trạng thái lãnh thổ khác nghĩa thường."),
 "Pop":(K,"Nhóm dân cư","Nhãn UI ngắn cần kiểm tra trong game."),
 "Population":(K,"Dân số","Tổng lượng Pop."),
 "Pop Type / Social Class":(A_,"Tầng lớp xã hội (thêm mục mới)","Theo nhãn hiển thị “Social Class”; tách khỏi “Đẳng cấp”."),
 "Estate":(S_,"Đẳng cấp; Điền trang","Nghĩa tài sản đất đai có thật trong nguồn."),
 "Nobility":(K,"Quý tộc","Thêm quy tắc: khi đối lập với Pop Type dùng “Đẳng cấp Quý tộc”."),
 "Noble":(L_,"Quý tộc","Liên kết với Nobility nhưng giữ bản ghi riêng."),
 "Clergy":(K,"Tăng lữ","Đánh đổi: “Tăng lữ” quen trong sử học nhưng gợi Phật giáo; “Giáo sĩ” trung tính nhưng trùng Cleric."),
 "Cleric":(A_,"Giáo sĩ (thêm mục mới)","Pop Type và cá nhân."),
 "Burghers":(L_,"Thị dân","Hai bản ghi (Estate, Pop Type) cùng bản dịch."),
 "Commoners":(A_,"Bình dân","Phương án: “Thường dân” (dễ hiểu là đối lập với quân nhân), “Thứ dân” (cổ). Chờ Project Owner."),
 "Peasants":(K,"Nông dân","Không dùng cho Estate Commoners."),
 "Levy":(S_,"Quân trưng tập (đơn vị); Trưng tập (hành động); Đánh thuế (tài chính)","Cấm “thuế” cho nghĩa quân sự."),
 "Regiment":(A_,"Trung đoàn","Đánh đổi: quen thuộc, nhưng là thuật ngữ quân sự hiện đại; phương án “Đội quân” mơ hồ. Pending."),
 "Standing Army":(L_,"Quân thường trực","Liên kết Regular Army; loại trừ Levy."),
 "Regular Army":(L_,"Quân đội chính quy","Cùng lực lượng với Standing Army theo định nghĩa."),
 "Stability":(K,"Ổn định","Chỉ số riêng."),
 "Legitimacy":(K,"Chính danh","Không dùng “hợp pháp” cho chỉ số."),
 "Prestige":(K,"Uy tín","Chỉ số đối ngoại."),
 "Opinion":(S_,"Thiện cảm (điểm quan hệ); Ý kiến / Quan điểm","Điểm số đo thích/ghét, không đo “ý kiến”."),
 "Trust":(A_,"Tin cậy (thêm mục mới)","Không gộp với Opinion."),
 "Authority":(S_,"Quyền uy (chỉ số); Chính quyền; Thẩm quyền","Pending: mẫu rà soát nhỏ."),
 "Power":(S_,"Quyền lực; Sức mạnh; Cường quốc","Cấm “nguồn điện”. Pending cho các chỉ số ghép."),
 "Control":(S_,"Độ kiểm soát (chỉ số); Kiểm soát / Chiếm giữ","Owner khác controller."),
 "Proximity":(P_,"Độ tiếp cận","Phương án: “Độ gần” (sát tiếng Anh, khó hiểu như chỉ số), “Độ liên thông” (gợi mạng lưới, trùng Connectivity)."),
 "Religion":(K,"Tôn giáo","Khái niệm cơ chế."),
 "Faith":(L_,"Đức tin (văn xuôi); Tín ngưỡng / Tôn giáo (chỉ một tôn giáo)","Liên kết Religion; Pending."),
 "Industry":(S_,"Ngành sản xuất (cơ chế); Ngành / Nghề; Sự cần mẫn","Pending; tránh “công nghiệp” cho bối cảnh tiền công nghiệp."),
}
assert set(REC) == set(T), set(T) ^ set(REC)
r_ = [f"# EU5VH — Glossary Review Recommendations (Pass 2)\n\n{HEAD}",
f"""Khuyến nghị là đầu vào cho Project Owner. Các bản dịch là **Inference**; dẫn chứng chứng minh **nghĩa**, không chứng minh cách chọn từ tiếng Việt. “Chuyển từ Pending sang Draft” cũng chỉ là khuyến nghị, chưa được thực hiện.

## Phán định ban đầu và rà soát độc lập

- **Phán định ban đầu (Pass 2):** {fmt(ST['rows_reviewed'])} dòng trong `annotations.tsv` / CSV (`review_status = REVIEWED`) do **một người khảo sát** thực hiện, gắn với {ST['senses_identified']} nghĩa trong `senses.tsv`. Đây là phán định sơ bộ; **chưa phải Confirmed TermBinding và chưa phải Approved thuật ngữ**.
- **Rà soát độc lập lần hai:** **chưa thực hiện ({ST['rows_independent_reviewed']}/{fmt(ST['rows_reviewed'])} dòng)**; {fmt(ST['rows_independent_review_needed'])} dòng được đánh dấu ưu tiên rà soát độc lập (không đạt đồng thời Direct + Cao). Kết quả độc lập phải ghi ở sổ riêng, không sửa/ghi đè phán định ban đầu; quy trình chi tiết ở mục “Quy trình rà soát độc lập lần hai theo cụm” bên dưới.
- **Approved:** hiện **0 thuật ngữ Approved**. Mô hình phê duyệt theo đơn vị thuật ngữ/nghĩa cụ thể (Concept + locale + dạng từ gắn revision) và không kế thừa cho toàn Lexeme; xem `GLOSSARY_SEMANTIC_MODEL.md`.

## Quyết định cần Project Owner

1. **Commoners:** Bình dân / Thường dân / Thứ dân.
2. **Overlord:** Tông chủ / Chủ quốc / Bá chủ.
3. **Personal Union:** đổi sang “Liên hiệp cá nhân” hay giữ “Liên minh cá nhân”.
4. **Opinion:** đổi sang “Thiện cảm”.
5. **Clergy và Cleric:** “Tăng lữ” cho Estate, “Giáo sĩ” cho Pop.
6. **Proximity:** Độ tiếp cận / Độ gần / Độ liên thông.
7. **Regiment:** chấp nhận “Trung đoàn” hay chọn từ mang tính lịch sử hơn.
8. **Bản Việt hiện có:** xác nhận không dùng làm chuẩn, và có mở đợt rà soát thuật ngữ riêng hay không.
9. **Các quyết định về mô hình đa nghĩa, phân phối CSV, quy trình rà soát độc lập và khoảng trống EU5VH-DATA-001:** xem `GLOSSARY_EVIDENCE_REPORT.md` mục 9.

## Khuyến nghị theo thuật ngữ
"""]
for g, l in GROUPS:
    r_.append(f"\n### {g}\n\n| Thuật ngữ | Khuyến nghị | Đề xuất | Lý do / đánh đổi | Căn cứ |\n|---|---|---|---|---|\n")
    for t in l:
        a, v, why = REC[t]
        ev = "; ".join(cite(t, s["sense_id"], 1) for s in SENSES if s["term"] == t and keys_of(t, s["sense_id"]))
        r_.append(f"| {t} | {a} | {v} | {why} | {ev} |\n")
r_.append(f"""
## Quy trình rà soát độc lập lần hai theo cụm

### Nguyên tắc

1. **Độc lập với phán định ban đầu:** người rà soát lần hai không phải người đã tạo `annotations.tsv`/`senses.tsv`; trước khi ghi kết quả độc lập không được xem `sense_id`, `evidence_type`, `confidence` của phán định ban đầu (chỉ xem key, văn bản nguồn, ngữ cảnh, `match_types`, domain).
2. **Không ghi đè lịch sử:** không sửa `senses.tsv`, `annotations.tsv`, CSV hoặc bất kỳ phán định ban đầu nào. Kết quả rà soát độc lập ghi ở sổ riêng (đề xuất `scripts/glossary/independent_reviews.tsv`, **chưa tạo** vì chưa có kết quả), giữ cả phán định ban đầu và kết quả độc lập để đối chiếu.
3. **Bằng chứng trước, phán định sau:** mỗi kết quả phải dẫn key nguồn/trích đoạn/ngữ cảnh; không suy từ mặt chữ hoặc từ bản dịch hiện có. Nếu thiếu bằng chứng, ghi `Defer` thay vì đoán.
4. **Rà soát độc lập không phải phê duyệt thuật ngữ:** kể cả khi Confirm, chỉ có thể đề xuất Confirmed TermBinding cho sense đó; Approved thuật ngữ vẫn cần quyết định riêng theo từng term/sense và Project Owner. Không tự đổi trạng thái Foundation (vẫn Draft/Pending, 0 Approved).
5. **Khóa phiên bản:** mọi rà soát gắn commit nguồn `{ST['source_rev']}`, SHA-256 CSV `{ST['csv_sha256']}`, phiên bản `senses.tsv`/`annotations.tsv` và ngày/người thực hiện; không trộn kết quả giữa các revision.
6. **Tách bạch “phán định ban đầu” và “kết quả rà soát độc lập”:** báo cáo của từng cụm phải có hai phần riêng: (a) phán định ban đầu (hiện có, giữ nguyên); (b) kết quả rà soát độc lập (hiện trống). Không thay số liệu ban đầu bằng số liệu sau rà soát.

### Bảng phân biệt

| Tiêu chí | Phán định ban đầu (Pass 2) | Rà soát độc lập lần hai |
|---|---|---|
| Người thực hiện | Một người khảo sát (chưa ghi danh trong artifact) | Người thứ hai độc lập, không phải tác giả phán định ban đầu |
| Đầu vào | Entry nguồn + ngữ cảnh + `senses.tsv`; mẫu chọn có chủ đích | Cùng commit nguồn + key/giá trị nguồn + `senses.tsv`; không xem sense/confidence ban đầu trước khi ghi kết quả |
| Nơi ghi | `scripts/glossary/annotations.tsv`, CSV `review_status = REVIEWED` | Sổ riêng `scripts/glossary/independent_reviews.tsv` (đề xuất, chưa tạo); không sửa file ban đầu |
| Trường kết quả | `sense_id`, `evidence_type`, `confidence`, `note` | `independent_sense_id`, `independent_evidence_type`, `independent_confidence`, `outcome` (Confirm/Request Changes/Reject/Defer), `rationale`, `evidence_keys`, người rà soát, ngày |
| Trạng thái hiện tại | {fmt(ST['rows_reviewed'])} dòng / {ST['senses_identified']} nghĩa; một người; chưa độc lập | **0 dòng**; chưa thực hiện |
| Hiệu lực | Phán định sơ bộ, không phải Confirmed/Approved | Đề xuất xác nhận/phản biện độc lập; đồng thuận → có thể đề xuất Confirmed TermBinding; bất đồng → Project Owner; không tự Approved |

### Phạm vi và ưu tiên

Tổng dòng đã rà soát ban đầu: {fmt(ST['rows_reviewed'])}. Ưu tiên theo 3 mức (không phải mẫu xác suất):

- **P1 — Tin cậy Trung bình:** {ST['review_confidence']['Trung bình']} dòng (gồm Contextual và Structural; xem phân bố từng thuật ngữ ở báo cáo mục 2). Rà soát độc lập trước tiên.
- **P2 — Tin cậy Cao nhưng bằng chứng không phải Direct:** {ST['review_confidence']['Cao'] - ST['review_evidence']['Direct']} dòng (Contextual/Structural). Rà soát ngay sau P1 vì chưa có văn bản định nghĩa trực tiếp.
- **P3 — Direct + Cao:** {ST['rows_high_confidence_direct']} dòng. Vẫn thuộc mẫu rà soát theo cụm để kiểm tra tính nhất quán; không miễn kiểm tra.
- **Ngoài 741 dòng đã rà soát:** còn {fmt(ST['rows'] - ST['rows_reviewed'])} dòng `INDEX_ONLY` chưa đọc ngữ nghĩa. Nếu muốn mở rộng rà soát độc lập ra các dòng này, phải định nghĩa trước phương pháp chọn mẫu xác suất/phân tầng (khung mẫu, đơn vị, cỡ mẫu, seed, trọng số, sai số) hoặc rà soát toàn bộ; nếu chỉ chọn thuận tiện thì kết quả chỉ mô tả các dòng đã chọn, **không** kết luận thống kê cho toàn bộ nguồn.

### Các bước thực hiện

1. **Chuẩn bị (khóa đầu vào):** xác nhận commit nguồn, SHA-256 CSV, danh sách key theo cụm; tách danh sách ban đầu và che các cột phán định (`sense_id`, `evidence_type`, `confidence`) khỏi bản gửi người rà soát độc lập.
2. **Đọc độc lập:** người rà soát đọc entry nguồn (và ngữ cảnh tệp/nhóm key khi cần), tự xác định nghĩa theo `senses.tsv` hoặc đề xuất sense mới (`NEW:<slug>`), hoặc ghi `không phải thuật ngữ` (nghĩa thông thường/tên riêng), hoặc `Defer` (thiếu bằng chứng).
3. **Ghi kết quả độc lập trước khi đối chiếu:** ghi `independent_sense_id`, `independent_evidence_type`, `independent_confidence`, `outcome`, lý do, key/trích đoạn bằng chứng vào sổ riêng.
4. **Mở niêm phong và đối chiếu:** so sánh với phán định ban đầu; ghi `agreement` (agree/disagree/unresolved) và bảo toàn cả hai kết quả. Không sửa phán định ban đầu.
5. **Xử lý bất đồng:** thảo luận dựa trên bằng chứng; nếu vẫn bất đồng, ghi `unresolved`/`Defer` và chuyển Project Owner. Mọi thay đổi đề xuất phải ghi rõ lý do, không tự áp dụng vào `senses.tsv`/`annotations.tsv`.
6. **Tổng hợp và báo cáo:** cập nhật bảng riêng “kết quả rà soát độc lập” theo cụm (số Confirm/Request Changes/Reject/Defer, tỷ lệ đồng thuận mô tả trên các dòng đã rà soát, số unresolved); giữ nguyên phần phán định ban đầu. Mọi thay đổi artifact tiếp theo cần thay đổi riêng + ReviewDecision; không tự đổi trạng thái Approved.

### Biểu mẫu ghi kết quả (đề xuất, chưa tạo file)

| Trường | Ý nghĩa |
|---|---|
| `review_round` | Vòng rà soát (ví dụ `pass2-independent-1`) |
| `cluster` | Một trong 7 cụm bên dưới |
| `lexeme` | Nhãn Lexeme tiếng Anh (ví dụ `State`) |
| `independent_reviewer` | Người rà soát độc lập (định danh, không phải tác giả ban đầu) |
| `localization_key` | Key nguồn được rà soát |
| `source_rev` | Commit nguồn cố định `{ST['source_rev']}` |
| `initial_sense_id` | Phán định ban đầu (chép từ `annotations.tsv`, không sửa) |
| `initial_evidence_type` | Direct/Contextual/Structural của phán định ban đầu |
| `initial_confidence` | Cao/Trung bình của phán định ban đầu |
| `independent_sense_id` | Sense độc lập (hoặc `NEW:<slug>`; ghi trước khi đối chiếu) |
| `independent_evidence_type` | Direct/Contextual/Structural/Inference theo bằng chứng độc lập |
| `independent_confidence` | Cao/Trung bình theo đánh giá độc lập |
| `outcome` | `Confirm` / `Request Changes` / `Reject` / `Defer` |
| `agreement` | `agree` / `disagree` / `unresolved` |
| `rationale` | Lý do ngắn gọn, nêu bằng chứng hoặc điểm thiếu |
| `evidence_keys` | Key/trích đoạn nguồn cụ thể |
| `reviewed_at` | Ngày giờ rà soát |

### Tiêu chí hoàn tất một cụm

- Mọi dòng thuộc cụm đã có bản ghi độc lập (tối thiểu toàn bộ P1/P2, và P3 nếu chọn rà soát đầy đủ cụm).
- Mọi bất đồng đã được ghi lý do: hoặc thống nhất bằng bằng chứng, hoặc chuyển Project Owner (`unresolved`/`Defer`).
- Báo cáo cụm có hai phần riêng biệt: phán định ban đầu (không đổi) và kết quả rà soát độc lập; nêu rõ phạm vi đã rà soát và giới hạn suy rộng.
- Không có thuật ngữ nào tự động chuyển Approved; đề xuất thay đổi `senses.tsv`/`annotations.tsv`/schema (nếu có) được ghi thành thay đổi riêng để Project Owner quyết định.

### Thứ tự ưu tiên đề xuất (có thể điều chỉnh)

| Ưu tiên | Cụm | Lý do chính |
|---:|---|---|
| 1 | Annexation / Integration | Chồng lấn nghĩa cao nhất (annex_prose dùng “integration” cho sáp nhập); 22/38 dòng Trung bình; 33/38 cần rà soát độc lập |
| 2 | Subject / Vassal / Tributary / Overlord | 70 dòng ban đầu, 58 cần rà soát độc lập, 10 nghĩa; bản Việt hiện có lẫn “chư hầu/chủ thể/thần dân” |
| 3 | Estate / Commoners / Peasants / Pop Type | 77 dòng, 49 Trung bình, 66 cần rà soát độc lập; đang chờ quyết định từ cho Commoners; Estate vs Pop Type dễ lẫn |
| 4 | Control / Proximity | 53 dòng, 32 Trung bình, 47 cần rà soát độc lập; phân biệt chỉ số Control / controller / Proximity / Connectivity |
| 5 | Country / State / Nation | Khối lượng Tầng 1 lớn nhất (9.049 dòng) nhưng bao phủ chỉ 0,44%; State có 4 nghĩa, 25/25 dòng Contextual, 19 Trung bình |
| 6 | Opinion / Trust | 39 dòng, 33 cần rà soát độc lập; Opinion có 25/25 tin cậy Cao nhưng 22/25 chỉ Contextual; dễ gộp “ý kiến/thiện cảm/tin cậy” |
| 7 | Levy / Regiment / Standing Army | 39 dòng, 30/39 chỉ Contextual/Structural; dễ lẫn Levy quân sự với “thuế”, Regiment với Levy/Standing Army |

### Chi tiết 7 cụm rà soát

Mỗi cụm dưới đây ghi **phán định ban đầu** (giữ nguyên) và trạng thái **rà soát độc lập** (hiện 0/… — chưa thực hiện). Người rà soát độc lập phải trả lời các câu hỏi trọng tâm và kiểm tra bằng chứng được nêu; nếu phát hiện sense mới phải đề xuất bổ sung thay vì gán ép vào sense cũ.
""")
for idx, (name, ts) in enumerate(CLUSTERS, 1):
    s = cluster_summary(ts)
    r_.append(f"""
#### Cụm {idx} — {name}

**Phán định ban đầu:** {fmt(s['rows'])} dòng Tầng 1 · {fmt(s['reviewed'])} đã rà soát ({pct(s['reviewed'], s['rows'])}) · {s['senses']} nghĩa · Tin cậy Cao {s['cao']} / Trung bình {s['tb']} · Bằng chứng D {s['direct']} / C {s['contextual']} / S {s['structural']} · **Cần rà soát độc lập {fmt(s['independent'])} dòng**. **Đã rà soát độc lập: 0 dòng (chưa thực hiện).**

| Thuật ngữ | Nghĩa (`sense_id`) | Khái niệm (rút gọn) | Đề xuất (Draft) | Dòng T2 | Tin cậy (Cao/TB) | Bằng chứng (D/C/S) | Cần rà soát độc lập |
|---|---|---|---|---:|---|---|---:|
""")
    for t in ts:
        for sense in sense_rows(t):
            n, conf, ev, indep = sense_note_stats(t, sense["sense_id"])
            ev_txt = f"{ev.get('Direct', 0)}/{ev.get('Contextual', 0)}/{ev.get('Structural', 0)}"
            conf_txt = f"{conf.get('Cao', 0)}/{conf.get('Trung bình', 0)}"
            r_.append(f"| {t} | `{sense['sense_id']}` | {clip(sense['concept'], 90)} | {clip(sense['vietnamese'], 70)} | {n} | {conf_txt} | {ev_txt} | {indep} |\n")
    r_.append("\n**Câu hỏi trọng tâm cho người rà soát độc lập:**\n\n" + "".join(f"- {q}\n" for q in CLUSTER_GUIDE[name]["questions"]))
    r_.append(f"\n**Bằng chứng cần kiểm tra:** {CLUSTER_GUIDE[name]['evidence']}\n")
    r_.append(f"\n**Kết quả rà soát độc lập:** chưa thực hiện (0/{fmt(s['reviewed'])} dòng); ghi vào sổ riêng theo biểu mẫu ở trên, đối chiếu với phán định ban đầu nhưng không ghi đè.\n")

r_.append(f"""
### Giới hạn thống kê của mẫu rà soát

Mẫu Tầng 2 được chọn có chủ đích để bao phủ định nghĩa/nhãn và mẫu đại diện theo băm key; **không phải mẫu xác suất hay mẫu đại diện thống kê**. Vì vậy:

- Tỷ lệ bao phủ theo từng thuật ngữ chỉ là tỷ lệ dòng Tầng 1 đã đọc ngữ nghĩa, **không** ước lượng độ chính xác hay phân bố nghĩa trong toàn bộ nguồn.
- Số nghĩa đã nhận diện ({ST['senses_identified']}) là số sense trong `senses.tsv` đã có ít nhất một dòng rà soát; có thể còn nghĩa chưa thấy. Không được suy “thuật ngữ chỉ có N nghĩa” từ số này.
- Số dòng “cần rà soát độc lập” ({fmt(ST['rows_independent_review_needed'])}) là tiêu chí ưu tiên dựa trên loại bằng chứng/mức tin cậy, không phải ước lượng tỷ lệ sai sót.
- Nếu muốn kết luận thống kê (ví dụ ước lượng độ chính xác xếp nghĩa của một cụm), phải định nghĩa trước phương pháp chọn mẫu phù hợp (xác suất/phân tầng, khung mẫu, đơn vị lấy mẫu, cỡ mẫu, seed, trọng số, khoảng tin cậy) hoặc rà soát toàn bộ; chọn mẫu thuận tiện chỉ được mô tả cho các dòng đã chọn.

### Liên kết

- Mô hình đa nghĩa & đối chiếu `EU5VH-DATA-001`: `GLOSSARY_SEMANTIC_MODEL.md`.
- Thống kê chuẩn, phân phối CSV và quyết định cần Project Owner: `GLOSSARY_EVIDENCE_REPORT.md`.
""")
(OUT / "GLOSSARY_REVIEW_RECOMMENDATIONS.md").write_text("".join(r_), encoding="utf-8")
# ---------------------------------------------------------------- semantic model
m = [f"# EU5VH — Multi-sense Terminology Model & EU5VH-DATA-001 Concordance (DRAFT)\n\n{HEAD}",
f"""- Tài liệu tham chiếu: `EU5VH-DATA-001` v0.4 (DRAFT, PR #5) — **không sửa đổi** trong PR này.
- Phạm vi: đề xuất mô hình đa nghĩa cho Glossary Review (Evidence Pass 2), ánh xạ sang `EU5VH-DATA-001` và quy tắc phê duyệt theo term/sense.
- Không làm gì trong tài liệu này: không sửa `EU5VH-DATA-001`, không sửa Glossary Foundation v0.3, không sửa `.yml`, không tạo record/ID/migration, không phê duyệt thuật ngữ nào (0 Approved), không sửa PR #3/#5.

Foundation `EU5VH-LDM-001/002/003/004 v0.1` đã được Project Owner phê duyệt. Trong Pass 2:

| Thành phần nghiên cứu | Cách hiểu đúng |
|---|---|
| Lexeme | Nhãn mặt chữ tiếng Anh trong khảo sát; không phải canonical entity mới |
| Sense | Đơn vị phân loại nghĩa phục vụ phân tích; không phải canonical entity mới |
| `concept` | Mô tả hoặc giả thuyết về nghĩa; không mặc nhiên là Concept record |
| `sense_id` | Mã phân loại nội bộ; không phải ID Concept hoặc Term |
| Vietnamese proposal | Đề xuất bản dịch Draft/Inference; không phải Term đã Approved |
| TermBinding proposal | Giả thuyết ngữ cảnh; chưa phải TermBinding đã xác nhận |
| Evidence columns | Dữ liệu nghiên cứu ban đầu; chưa mặc nhiên là EvidenceRecord chuẩn |
| Review status | Trạng thái khảo sát; không phải ReviewDecision hoặc Approval |

Dữ liệu này có thể cung cấp đầu vào cho `SourceStringRevision`, `SourceObservation`, `Concept`, `Term`, `TermBinding`, `EvidenceRecord`, và `ReviewDecision`. PR #6 không triển khai hoặc tạo các record đó. Không có canonical entity Lexeme/Sense được thêm vào Foundation v0.1.

## 1. Mục đích

Pass 2 phát hiện nhiều thuật ngữ tiếng Anh có nhiều nghĩa ngữ cảnh khác nhau (ví dụ `State` có 4 nghĩa, `Subject` có 4, `Integration` có 3). Tài liệu này định nghĩa mô hình tách **Lexeme** (mặt chữ tiếng Anh) khỏi **Concept** (nghĩa), gắn mỗi nghĩa với một **Sense** và một **Term tiếng Việt riêng**, mô tả cách **TermBinding** biểu diễn điều kiện ngữ cảnh, và xác định phạm vi của **Approved** để tránh phê duyệt lan theo Lexeme. Đồng thời tài liệu đối chiếu các khái niệm này với `EU5VH-DATA-001` v0.4 mà không thay đổi Data Model.

## 2. Mô hình đa nghĩa

### 2.1. Các thành phần

| Thành phần | Định nghĩa | Ví dụ | Trạng thái trong Pass 2 hiện tại |
|---|---|---|---|
| **Lexeme** | Mặt chữ/dạng từ tiếng Anh như xuất hiện trong nguồn; **không phải nghĩa**. Dùng để gom các nghĩa cùng mặt chữ. | `State`, `Subject`, `Integration`, `Levy` | Cột `term` trong `senses.tsv`/`annotations.tsv`/CSV đóng vai trò nhãn Lexeme (chưa phải Concept hay Term chính thức) |
| **Concept** | Ý nghĩa cơ chế/lịch sử hoặc nghĩa ngôn ngữ chung dưới một cách dùng; xác định từ bằng chứng nguồn | Thực thể chính trị có chủ quyền; bộ máy quyền lực; trạng thái địa lý | Cột `concept` (mô tả văn xuôi); chưa có `concept_id` ổn định |
| **Sense** | Một cặp Lexeme × Concept được dùng trong ngữ cảnh cụ thể (đơn vị phân biệt nghĩa) | `State` + `apparatus`; `Subject` + `dependency`; `Integration` + `location_status` | Dòng `(term, sense_id)` trong `senses.tsv`; `sense_id` là mã phân tích, không phải `term_id` được phê duyệt |
| **Term tiếng Việt** | Biểu đạt trong locale `vi` cho một Concept/Sense; có preferred form, alternatives, forbidden forms, usage rule | “Quốc gia”; “Nhà nước”; “Tình trạng / Trạng thái”; “Hợp nhất” | Cột `vietnamese` trong `senses.tsv` (đề xuất Draft/Inference; chưa phải Approved) |
| **TermBinding** | Liên kết một occurrence/span bản dịch với Concept + Term, kèm **điều kiện ngữ cảnh** và trạng thái binding | Binding cho key `game_concept_control` → Control/location_value; key `diplomatic_annex.1.desc` → Integration/annex_prose | Chưa tạo record TermBinding; `annotations.tsv` là phân loại entry nguồn ban đầu; `REVIEWED` không phải Confirmed |
| **EvidenceRecord** | Bằng chứng cho phán định (nguồn, locator, loại, trạng thái, confidence) | Direct từ định nghĩa; Contextual từ câu chữ; Structural từ key | `evidence_type`, `confidence`, `note` trong `annotations.tsv`; chưa tạo record độc lập |
| **ReviewDecision** | Quyết định của con người trên revision/đơn vị cụ thể | Approve/Request Changes/Reject/Defer cho một term/sense/revision | Chưa có; 0 rà soát độc lập; 0 Approved |

### 2.2. Sơ đồ

```
Lexeme "State" (en)
  ├── Sense state:polity      ──► Concept (thực thể nhà nước/quốc gia)   ──► Term vi: "Nhà nước / Quốc gia"
  ├── Sense state:apparatus   ──► Concept (bộ máy quyền lực)             ──► Term vi: "Nhà nước"
  ├── Sense state:condition   ──► Concept (trạng thái/tình trạng)        ──► Term vi: "Tình trạng / Trạng thái"
  └── Sense state:compound    ──► Concept (thành phần từ ghép)           ──► Term vi: theo từ ghép (thành bang, quốc giáo…)

TermBinding = (occurrence/span bản dịch) + Concept + Term + điều kiện ngữ cảnh + trạng thái (Suggested/Confirmed/Rejected)
Approved = quyết định trên một term_id/sense cụ thể (Concept + locale + dạng từ + revision), KHÔNG trên toàn Lexeme
```

### 2.3. Quy tắc mô hình

1. **M1 — Lexeme ≠ Concept.** Mặt chữ tiếng Anh trùng nhau không chứng minh cùng nghĩa; khớp chuỗi chỉ là tín hiệu ứng viên (`match_types`).
2. **M2 — Một Lexeme có nhiều Concept/Sense.** Ví dụ `State` → `polity`, `apparatus`, `condition`, `compound`; `Subject` → `dependency`, `people`, `topic`, `liable`; `Integration` → `location_status`, `annex_prose`, `general`.
3. **M3 — Mỗi Sense có Term tiếng Việt riêng.** Mỗi Sense sở hữu một bản ghi Term tiếng Việt riêng theo Concept của nó (kể cả khi mặt chữ tiếng Việt trùng nhau như “Nhà nước” cho `apparatus` và `polity`); không gộp Term của các Sense khác nhau thành một Term chung.
4. **M4 — Nghĩa ngôn ngữ chung không phải thuật ngữ.** Các Sense như `State/condition`, `Subject/topic`, `Subject/liable`, `Integration/general` được đánh dấu rõ là nghĩa thông thường/ngữ pháp, không dùng làm chuẩn dịch thuật ngữ cơ chế.
5. **M5 — TermBinding mang điều kiện ngữ cảnh.** Binding phải ghi điều kiện nhận diện (key/localization context, `match_types`, domain, câu chữ/ngữ cảnh, quan hệ với sense khác), không chỉ gắn nhãn từ đơn lẻ. Cùng một Lexeme có thể cần nhiều binding theo ngữ cảnh.
6. **M6 — Trạng thái binding.** Suggested/initial khi mới đề xuất; Confirmed chỉ sau quy trình rà soát độc lập/được định nghĩa; Rejected khi bị bác. Pass 2 `REVIEWED` là phán định ban đầu một người, tương đương ứng viên Suggested, **không phải Confirmed**.
7. **M7 — Approved theo đơn vị thuật ngữ/nghĩa cụ thể.** Approved chỉ áp dụng cho một term unit/sense cụ thể (Concept + locale + dạng từ, gắn source revision cụ thể nếu là bản dịch), có ReviewDecision của con người. **Không** tự động áp dụng cho toàn bộ Lexeme, không lan sang nghĩa khác cùng mặt chữ, không lan sang locale khác.
8. **M8 — Không kế thừa phê duyệt.** Thay đổi source revision/dạng từ/nghĩa cần đánh giá lại; không tự động chuyển Approved cũ sang bản mới hoặc sang sense khác.
9. **M9 — Chưa có gì được phê duyệt.** Mọi đề xuất tiếng Việt trong Pass 2 là Draft/Inference; hiện **0 thuật ngữ Approved**.

### 2.4. Ví dụ đa nghĩa có bằng chứng Pass 2

"""]
for t in ["State", "Subject", "Integration"]:
    m.append(f"\n#### {t}\n\n| Sense | Concept | Term tiếng Việt (Draft) | Ghi chú ngữ cảnh / quan hệ |\n|---|---|---|---|\n")
    for s in sense_rows(t):
        m.append(f"| `{s['sense_id']}` | {s['concept']} | {s['vietnamese']} | {s['relation']} |\n")
m.append(f"""
Tổng hợp toàn bộ {ST['terms_count']} Lexeme: {ST['senses_identified']} sense đã nhận diện; {len(MULTI)}/{ST['terms_count']} Lexeme có nhiều hơn một sense. Bảng đầy đủ các Lexeme đa nghĩa:

| Lexeme | Số nghĩa | Sense (số dòng Tầng 2) |
|---|---:|---|
""")
m += [f"| {t} | {len(T[t]['senses'])} | " + ", ".join(f"`{k}` ({n})" for k, n in sorted(T[t]['senses'].items(), key=lambda x: -x[1])) + " |\n" for t in MULTI]

m.append("""
## 3. Hiện trạng Pass 2 và ánh xạ dữ liệu

Pass 2 hiện có: {terms} thuật ngữ/Lexeme, {senses} sense, {reviewed} dòng đã rà soát ngữ nghĩa trên {rows} dòng Tầng 1 ({coverage}), {indep} dòng cần rà soát độc lập theo tiêu chí ưu tiên, **0 dòng đã rà soát độc lập**, **0 thuật ngữ Approved**. Không có TermBinding/ReviewDecision độc lập nào được tạo.

| Trường/cột Pass 2 | Ý nghĩa theo mô hình | Cảnh báo sử dụng |
|---|---|---|
| `term` | Nhãn Lexeme tiếng Anh dùng để gom các sense | Không phải `concept_id` hay `term_id` chính thức |
| `sense_id` | Mã sense phân tích trong phạm vi một Lexeme | Chưa có tại `EU5VH-DATA-001`; không phải ID ổn định toàn cục |
| `concept` | Mô tả Concept bằng văn xuôi | Chưa có `concept_id`/`concept_status`; một số là nghĩa ngôn ngữ chung, không phải thuật ngữ cơ chế |
| `vietnamese` / `vietnamese_proposal` | Đề xuất Term tiếng Việt (preferred form dự kiến) cho sense | Là Draft/Inference; chưa Approved; alternatives/forbidden chưa có cấu trúc riêng |
| `relation_note` / `relation` | Ghi chú quan hệ, ngữ cảnh, đánh đổi khi dùng | Đầu vào cho `usage_rule`/điều kiện TermBinding; chưa phải trường có cấu trúc |
| `match_types` | Tín hiệu tìm kiếm ứng viên (visible_word, concept_link, variable_ref, display_function, key_context) | Không phải bằng chứng nghĩa; `visible_word` có thể khớp dư |
| `evidence_type` | Direct/Contextual/Structural/Inference của phán định ban đầu | Direct = văn bản định nghĩa/nhãn; Contextual/Structural = suy luận ngữ cảnh/cấu trúc |
| `confidence` | Mức tin cậy chủ quan Cao/Trung bình của việc xếp nghĩa | Không phải xác suất; không phải thống kê đại diện |
| `review_status` | `INDEX_ONLY` (chưa đọc nghĩa) hoặc `REVIEWED` (phán định ban đầu một người) | `REVIEWED` **không** phải Confirmed TermBinding, càng không phải Approved |
| `domain` | Lĩnh vực suy theo tên tệp/thư mục | Chỉ là tín hiệu ngữ cảnh; tỷ lệ “Khác” cao |

**Không suy rộng thống kê:** {reviewed}/{rows} dòng Tầng 1 đã rà soát ({coverage}) là mẫu chọn có chủ đích, không phải mẫu xác suất/đại diện; số sense là cận dưới; không dùng các tỷ lệ này để suy rộng độ chính xác hay phân bố nghĩa cho toàn bộ nguồn.
""".format(terms=ST['terms_count'], senses=ST['senses_identified'], reviewed=fmt(ST['rows_reviewed']),
          rows=fmt(ST['rows']), coverage=pct(ST['rows_reviewed'], ST['rows']),
          indep=fmt(ST['rows_independent_review_needed'])))
m.append("""
## 4. Phạm vi phê duyệt (Approval)

**Quy tắc:** Approved chỉ áp dụng cho **một đơn vị thuật ngữ/nghĩa cụ thể** — tức một `term_id` gắn với Concept/Sense, locale và dạng từ (và với bản dịch là revision nguồn cụ thể), sau khi có ReviewDecision của con người được giao thẩm quyền. Approved **không** áp dụng cho toàn bộ Lexeme; không tự động áp dụng cho nghĩa khác cùng mặt chữ, cho alternative chưa được duyệt, cho locale khác hoặc cho source revision mới khi chưa đánh giá lại.

| Trạng thái Pass 2 | Ý nghĩa theo mô hình | Gần nhất với `EU5VH-DATA-001` | Có phải Approved? |
|---|---|---|---|
| `INDEX_ONLY` | Ứng viên khớp mẫu, chưa có phán định nghĩa | Chưa có sense binding; có thể xem là ứng viên chưa gắn | Không |
| `REVIEWED` + `confidence` | Phán định ban đầu một người (sense/evidence/confidence) | EvidenceRecord sơ bộ (Observed/Inferred) + đề xuất TermBinding ở mức Suggested/initial | Không |
| Kết quả rà soát độc lập Confirm (tương lai) | Hai người đồng thuận sense/bằng chứng; vẫn có thể còn bất đồng | Có thể đề xuất TermBinding Confirmed sau quy trình; chưa phải phê duyệt thuật ngữ | Không tự động |
| Quyết định phê duyệt thuật ngữ (tương lai) | Project Owner/người có thẩm quyền phê duyệt đúng term/sense + revision | Term Approved + ReviewDecision trên revision cụ thể (theo quy tắc DATA-001) | Có, trong phạm vi hẹp đã ghi |

**Liên hệ Glossary Foundation v0.3:** `GLOSSARY_SCHEMA.yaml` hiện có `concept_id` và `term_id` (mô tả `term_id` là “Stable identifier for the English source term and sense”; quy tắc định danh yêu cầu tạo `term_id` riêng khi một cách viết tiếng Anh biểu thị các nghĩa khác nhau). Mô hình này đề xuất làm rõ thêm **Lexeme** như khóa gom mặt chữ và **Sense** như đơn vị nghĩa; tuy nhiên PR #6 **không sửa** schema/Foundation v0.3. Nếu Project Owner chấp thuận, việc bổ sung trường/tài liệu hóa schema cần thực hiện ở thay đổi riêng.

## 5. Đối chiếu `EU5VH-DATA-001` v0.4

`EU5VH-DATA-001` v0.4 (DRAFT, PR #5, nhánh `docs/localization-data-model-v0.1`) định nghĩa Concept/Term (§5.12), TermBinding (§5.13), EvidenceRecord (§5.14), ReviewDecision (§5.15), status model (§8), identity/versioning (§9), duplicate policy (§7), export gates (§11) và ExportManifest (§5.17–5.18). Bảng dưới đây đối chiếu từng phần với nhu cầu của Pass 2; **không có thay đổi nào được thực hiện trên PR #5**.

| Phần của EU5VH-DATA-001 | Yêu cầu/nội dung trong DATA-001 | Pass 2 hiện tại | Mức tương thích và khoảng trống / cách xử lý đề xuất |
|---|---|---|---|
| File snapshot, entry, revision nguồn (§5.4–5.9, §9) | FileSnapshot, EntryOccurrence, SourceStringRevision bất biến; phân biệt raw_lexeme và parsed_value; thay đổi raw_lexeme tạo revision mới | Khóa commit `f00d85d3c54c3f138d0034020319c7b53dc58815`; đọc trực tiếp 584 tệp `.yml` qua `git show`; CSV ghi `source_file`/`source_line`/`localization_key`/`english_text` | **Tương thích một phần:** Pass 2 dùng source revision cố định và không sửa nguồn; nhưng CSV là chỉ mục phân tích phái sinh, không lưu `raw_lexeme`/`parsed_value`/span/hash từng entry và không thay thế SourceStringRevision/FileSnapshot. Khi triển khai cần gắn record theo Foundation hoặc một quyết định sau. |
| Concept (§5.12) | `concept_id`, definition, domain, source_evidence_refs, concept_status; một khái niệm có thể có nhiều Term theo locale | `senses.tsv` mô tả concept bằng văn xuôi (`concept`), gắn `term` + `sense_id`; `annotations.tsv` dẫn key nguồn | **Tương thích khái niệm:** có thể tạo Concept cho từng sense; thiếu `concept_id` ổn định, `concept_status`, danh sách evidence_refs có cấu trúc. Một số sense là nghĩa ngôn ngữ chung (`condition`, `compound`, `topic`, `liable`) cần đánh dấu không phải thuật ngữ cơ chế. |
| Term (§5.12) | `term_id`, `concept_id`, locale_id, preferred_form, alternatives, forbidden_forms, usage_rule, term_status, effective_from/to; một Concept có nhiều Term theo locale/ngữ cảnh | `senses.tsv` có một đề xuất `vietnamese` cho mỗi sense; `relation` ghi lưu ý/đánh đổi; Foundation v0.3 giữ trạng thái Draft/Pending (chưa map sang DATA-001) | **Tương thích một phần:** `vietnamese` là ứng viên preferred_form (locale vi); `relation` là đầu vào usage_rule; alternatives/forbidden/effective dates chưa có cấu trúc riêng; chưa có `term_id`. Bảng map status cần thống nhất (Foundation dùng `Pending Review`, DATA-001 dùng `Pending`). |
| Lexeme / Sense (không có entity riêng trong DATA-001) | DATA-001 nhấn mạnh một mặt chữ có thể ứng nhiều Concept; surface-word matching không xác định concept identity; không định nghĩa entity Lexeme hay Sense tách biệt | Pass 2 dùng `term` làm nhãn Lexeme, `(term, sense_id)` làm Sense, `concept` mô tả nghĩa; 87 sense trên 46 nhãn; `State` 4 sense, `Subject` 4, `Integration` 3 | **Khoảng trống:** DATA-001 đủ để biểu diễn các Concept và Term theo từng concept, nhưng thiếu cách gom mặt chữ (Lexeme) và nhãn Sense phân tích. Đề xuất: coi `sense_id` là khóa phân tích nội bộ Pass 2; hoặc Project Owner quyết định bổ sung Lexeme/Sense vào glossary schema/DATA-001 ở thay đổi riêng. Không tự sửa DATA-001. |
| TermBinding (§5.13) | `term_binding_id`, `translation_revision_id`, `concept_id`, `term_id`, `span_start`, `span_end`, `span_unit`, `binding_status` (Suggested/Confirmed/Rejected); gắn bản dịch hoặc span của nó với Concept + Term | `annotations.tsv` gắn entry nguồn với sense/evidence/confidence; chưa có TranslationRevision/span đích; `review_status=REVIEWED` là phán định ban đầu một người | **Tương thích nguyên tắc, thiếu trường:** TermBinding hiện chưa có trường tường minh cho điều kiện ngữ cảnh, evidence refs hay confidence; có thể dùng `Term.usage_rule` + EvidenceRecord + ReviewDecision liên kết, hoặc đề xuất bổ sung trường (Project Owner quyết định). Pass 2 chưa tạo TermBinding record; khi có bản dịch thật mới binding translation_revision + span. `REVIEWED` không được nâng thành Confirmed nếu chưa có quy trình độc lập. |
| EvidenceRecord (§5.14) | `evidence_id`, `evidence_type`, `source_reference`, `locator`, `observed_content_hash`, `collected_by`, `collected_at`, `confidence`, `evidence_status` (Observed/Inferred/Unverified), `notes` | `evidence_type` Direct/Contextual/Structural/Inference; `confidence` Cao/Trung bình; `note`; locator là `localization_key` + `source_file`/`source_line`; manifest SHA-256 theo tệp | **Tương thích một phần:** map Direct → Observed, Contextual/Structural/Inference → Inferred/Unverified tùy trường hợp; thiếu `evidence_id`, `observed_content_hash`, `collected_by/at`, mapping confidence; chưa có record EvidenceRecord độc lập. |
| ReviewDecision (§5.15) | `review_decision_id`, subject_type/subject_id, decision (Approve/Request Changes/Reject/Defer), reviewer, rationale, evidence_refs, decided_at; decision gắn exact artifact revision | `annotations.tsv` không có người/timestamp/rationale đầy đủ; 0 rà soát độc lập; 0 Approved; `REVIEWED` không phải ReviewDecision | **Khoảng trống quy trình:** cần sổ rà soát độc lập (đề xuất `independent_reviews.tsv`) với reviewer/rationale/evidence; chỉ sau đó mới có ReviewDecision đúng nghĩa. Phê duyệt thuật ngữ phải theo term/sense + revision cụ thể, không theo Lexeme. |
| Status model (§8) | Tách lifecycle: Term Draft/Pending/Approved/Deprecated; Translation Draft/Pending/Approved/Superseded/Rejected; Evidence Observed/Inferred/Unverified; QA Pass/Fail/Detect/Review Required/NA; Export Generated/Validated/Released | Tài liệu DRAFT — NOT APPROVED; Foundation v0.3 giữ Draft/Pending Review; Pass 2 có REVIEWED/INDEX_ONLY, Cao/Trung bình; không có Approved | **Tương thích về nguyên tắc:** không dùng một status chung; cần bảng map từ vựng (Foundation `Pending Review` ↔ DATA-001 `Pending`; Pass 2 `REVIEWED` không phải Confirmed/Approved). Không tự thay đổi trạng thái Foundation hay DATA-001. |
| Identity/duplicate policy (§7) | Bảo toàn mọi EntryOccurrence; không tự đoán loader behavior; duplicate không được collapse; unique constraint chưa được thiết lập | 584 tệp, 253.404 entry, 0 key trùng trên snapshot đã khóa; Pass 2 không tuyên bố unique constraint | **Tương thích:** “0 key trùng” là quan sát trên snapshot hiện tại, không chứng minh hành vi loader hay các build/mod khác; không dùng để suy ra uniqueness. |
| Export/distribution (§5.17–5.18, §11) | ExportPolicy + ExportManifest, Generated ≠ Validated ≠ Released; output hashes; duyệt bởi Project Owner | CSV 36 MB phân tích trong Git; chưa có ExportManifest/ExportPolicy; không phải bản xuất localization | **Không phải export:** CSV là tài liệu phân tích DRAFT; quyết định phân phối ở báo cáo mục 6 nên ghi hash/commit/nguồn và tách khỏi phê duyệt nội dung. Nếu sau này phân phối như artifact, có thể tham chiếu nguyên tắc ExportManifest (hash, phiên bản, trạng thái) nhưng cần quyết định riêng. |

### 5.1. Kết luận mức tương thích

- **Tương thích khái niệm: cao.** Các ý tưởng Concept, Term theo locale, TermBinding, EvidenceRecord, ReviewDecision và status riêng biệt của `EU5VH-DATA-001` v0.4 đáp ứng được yêu cầu đa nghĩa của Pass 2; pass 2 không phát hiện xung đột logic với DATA-001.
- **Tương thích cơ học: một phần.** Pass 2 chưa tạo các record/ID có cấu trúc theo DATA-001; thiếu Lexeme/Sense tường minh; TermBinding chưa có trường điều kiện ngữ cảnh/evidence refs; ReviewDecision/independent review chưa tồn tại; chưa có map trạng thái chính thức.
- **Không sửa DATA-001:** mọi khoảng trống trên là đầu vào cho Project Owner quyết định (xem `GLOSSARY_EVIDENCE_REPORT.md` mục 9), không phải thay đổi được thực hiện trong PR #6 hay PR #5.
- **Phê duyệt:** DATA-001 đã có nguyên tắc “một mặt chữ có thể ứng nhiều Concept; matching mặt chữ không xác định concept identity” và ReviewDecision gắn revision cụ thể; quy tắc “Approved theo term/sense, không theo Lexeme” của tài liệu này nhất quán và bổ sung yêu cầu không kế thừa phê duyệt.

## 6. Giới hạn, việc chưa làm và tài liệu liên quan

**Chưa làm / còn Pending:**

- Chưa rà soát độc lập dòng nào (0/{reviewed}); toàn bộ {reviewed} dòng là phán định ban đầu một người; 0 thuật ngữ Approved.
- Chưa tạo `concept_id`, `term_id`, `term_binding_id`, `evidence_id`, `review_decision_id` hay migration sang DATA-001; chưa có lược đồ lưu trữ.
- Chưa sửa `EU5VH-DATA-001` v0.4, `GLOSSARY_SCHEMA.yaml`, `EU5_GLOSSARY.md`, `GLOSSARY_REVIEW_QUEUE.md`, `translation_policy.md`, `GLOSSARY_CHANGELOG.md` (Foundation v0.3) hay bất kỳ `.yml` nào.
- Chưa có bằng chứng từ script/định nghĩa game hoặc kiểm chứng UI/độ dài nhãn; chưa xác minh độc lập phiên bản 1.4.10.
- Chưa có phương pháp chọn mẫu xác suất/phân tầng; không suy rộng thống kê từ mẫu Tầng 2; số nghĩa là cận dưới.
- Chưa quyết định phân phối CSV (xem báo cáo mục 6); CSV vẫn được giữ trong Git, không xóa trước khi có phương án tái lập/truy xuất được chấp thuận.

**Tài liệu liên quan:**

- `GLOSSARY_CONCORDANCE.md` — chỉ mục, cấu trúc CSV, thống kê và bằng chứng tiêu biểu.
- `GLOSSARY_EVIDENCE_REPORT.md` — báo cáo tổng hợp, đối chiếu DATA-001, phân phối CSV, quyết định cần Project Owner.
- `GLOSSARY_REVIEW_RECOMMENDATIONS.md` — khuyến nghị thuật ngữ và quy trình rà soát độc lập 7 cụm.
- `documentation/architecture/LOCALIZATION_DATA_MODEL.md` trên nhánh PR #5 — `EU5VH-DATA-001` v0.4 (DRAFT).
""".format(reviewed=fmt(ST['rows_reviewed'])))
(OUT / "GLOSSARY_SEMANTIC_MODEL.md").write_text("".join(m), encoding="utf-8")

