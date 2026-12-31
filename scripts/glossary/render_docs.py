#!/usr/bin/env python3
"""Render the three Markdown deliverables from stats.json, the TSV judgements and the CSV.

Run after build_concordance.py, from the repository root:
    python3 -I scripts/glossary/render_docs.py
"""
import csv, json, pathlib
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
        r = ROWS[term, a["key"]]
        out.append(f"`{a['key']}` ({r['source_file'][7:].replace('_l_english.yml','')})")
    return "; ".join(out)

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

Loại bằng chứng: **Direct** (văn bản định nghĩa/nhãn), **Contextual** (ngữ cảnh entry), **Structural** (key, quan hệ dữ liệu), **Inference** (suy luận). Cột `confidence` đo độ chắc của việc **xếp nghĩa**. Mọi **đề xuất tiếng Việt đều là Inference** của người khảo sát, kể cả khi dòng có Direct Evidence.

## 2. Phạm vi và phiên bản nguồn

- Commit nguồn: `{ST['source_rev']}` (commit ghi trong Source Evidence Register).
- Phiên bản 1.4.10: theo ghi nhận của tài liệu dự án; đợt này không tự xác minh được từ một metadata phiên bản.
- {ST['files_ok']}/{ST['files_total']} tệp đọc thành công; {fmt(ST['entries_total'])} entry; manifest kèm SHA-256 tại `scripts/glossary/source_manifest.csv`.
- Cột `vietnamese_reference` lấy từ `Europa Universalis V Viet hoa/` cùng commit ({ST['vi_files_matched']}/{ST['files_total']} tệp có bản tương ứng). Đây là **tham chiếu**, không phải bằng chứng nghĩa.

### Cấu trúc CSV

`term, term_scope, source_file, source_line, localization_key, english_text, vietnamese_reference, match_types, matched_forms, variables, domain, review_status, sense_id, concept, relation_note, vietnamese_proposal, evidence_type, confidence, limitation_note`

Dòng `INDEX_ONLY` để trống các cột phán định. `domain` được suy từ tên tệp/thư mục (Contextual), không từ nội dung.

## 3. Danh sách thuật ngữ đã khảo sát
"""]
for g, l in GROUPS:
    c.append(f"\n### {g}\n\n| Thuật ngữ | Phạm vi | Dòng | Có từ hiển thị | Số tệp | Đã rà soát |\n|---|---|---:|---:|---:|---:|\n")
    for t in l:
        scope = "liên quan" if any(r for r in [t] if t in ("Nation","King","Overlord","Pop Type / Social Class","Noble","Cleric","Regular Army","Trust","Religion")) else "Glossary/Queue"
        c.append(f"| {t} | {scope} | {fmt(T[t]['rows'])} | {fmt(T[t]['visible_rows'])} | {T[t]['files']} | {T[t]['reviewed']} |\n")
c.append("\n## 4. Nhóm ngữ cảnh\n\n| Lĩnh vực | Số dòng |\n|---|---:|\n")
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
            a = next((a for a in ks if a["key"].endswith("_desc")), ks[0]); r = ROWS[t, a["key"]]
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
| Dòng concordance (entry × thuật ngữ) | {fmt(ST['rows'])} |
| Dòng đã rà soát ngữ nghĩa | {fmt(ST['rows_reviewed'])} ({ST['rows_reviewed']/ST['rows']*100:.1f}%) |

## 2. Phân bố theo lĩnh vực

| Lĩnh vực (suy theo tên tệp) | Dòng | Tỷ lệ |
|---|---:|---:|
""" + "".join(f"| {k} | {fmt(v)} | {v/ST['rows']*100:.1f}% |\n" for k, v in ST["domains"].items()),
"""
## 3. Phát hiện chính

### 3.1. Đính chính Pass 1 (tệp cũ không bị sửa)

| Pass 1 / Glossary v0.3 ghi | Bằng chứng trong nguồn |
|---|---|
| Vassal, Tributary chưa được xác lập | Là Subject Type có nhãn và mô tả: `vassal_desc`, `tributary_desc` trong `subject_interactions_l_english.yml` |
| Overlord chưa có mục | `game_concept_overlord_desc` |
| Control, Proximity, Opinion, Core, Regiment chờ bằng chứng | Đều có `game_concept_*_desc` |
| Industry: chưa rõ có phải hệ thống | `game_concept_industry_promotion_desc` trong `industry_types_l_english.yml` |
| Standing Army chỉ xuất hiện mô tả trong Manpower | Còn được xác định trong `game_concept_regular_regiment_desc` |
| Pop Type | Nhãn hiển thị là “Social Class” (`game_concept_pop_type`) |

### 3.2. Bản Việt hiện có không dùng được làm chuẩn thuật ngữ

Một số nhãn khái niệm (xem cột `vietnamese_reference`):

| Key | Tiếng Anh | Bản hiện có |
|---|---|---|
""" + "".join(f"| `{k}` | {ROWS[t,k]['english_text']} | {ROWS[t,k]['vietnamese_reference']} |\n" for t, k in [
 ("Ruler","game_concept_ruler"),("Pop","game_concept_pop"),("Estate","game_concept_estate"),("Faith","game_concept_faith"),("Levy","game_concept_levy"),("Tributary","tributary"),("Control","game_concept_control")]),
f"""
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

## 4. Thuật ngữ có nhiều ngữ cảnh

| Thuật ngữ | Số nghĩa đã thấy | Nghĩa (số dòng Tầng 2) |
|---|---:|---|
""" + "".join(f"| {t} | {len(v['senses'])} | " + ", ".join(f"`{k}` ({n})" for k, n in sorted(v['senses'].items(), key=lambda x: -x[1])) + " |\n"
              for t, v in sorted(T.items(), key=lambda x: -len(x[1]['senses'])) if len(v['senses']) > 1),
"""
## 5. Thuật ngữ dễ bị nhầm lẫn

| Rủi ro | Mức | Lý do |
|---|---|---|
| Area / Region | Cao | Hai cấp bản đồ; bản hiện có dùng chung “khu vực” |
| Vassal / Tributary / Subject | Cao | Bản hiện có dùng “chư hầu” cho cả hai loại và “chủ thể/thần dân” cho Subject |
| Annexation / Integration | Cao | Văn xuôi dùng “integration” cho việc sáp nhập (`diplomatic_annex.1.desc`) |
| Nobility / Noble / Clergy / Cleric | Trung bình | Estate và Pop Type có thể ra cùng một từ tiếng Việt |
| Control (chỉ số) / controlled (chiếm giữ) | Cao | Cùng từ, hai khái niệm trên cùng Location |
| Power | Cao | Gồm cả “Great Power” là một quốc gia |
| Personal Union / Alliance | Trung bình | “Liên minh” dễ bị hiểu là Alliance |

## 6. Khoảng trống bằng chứng

- Chưa khảo sát như thuật ngữ độc lập: Union, Alliance, March, Dominion, Fiefdom, Appanage, Republic, Theocracy, Manpower, Colonized, Conquered, Culture, Dynasty. Đề xuất đưa vào Pass 3.
- Chưa đối chiếu tệp script/định nghĩa của game; kết luận cơ chế chỉ dựa trên localization.
- Chưa có kiểm chứng trong game (ảnh chụp UI, độ dài nhãn).

## 7. Giới hạn của phương pháp

1. Khớp mẫu tiếng Anh: có thể bỏ sót đại từ, từ đồng nghĩa (ví dụ “liege”, “suzerain”) và hàm hiển thị chưa liệt kê (ví dụ `GetCountryRankName`).
2. Khớp dư: nghĩa thông thường và tên riêng vẫn nằm trong chỉ mục; `INDEX_ONLY` không được hiểu là đúng khái niệm.
3. Tầng 2 rất nhỏ so với Tầng 1; nghĩa hiếm có thể chưa được thấy.
4. Một người khảo sát; phán định chưa được người thứ hai kiểm tra.
5. Lĩnh vực suy theo tên tệp; tỷ lệ “Khác” cao.

## 8. Tái lập

```bash
python3 -I scripts/glossary/build_concordance.py
python3 -I scripts/glossary/render_docs.py
python3 -I scripts/glossary/verify.py
```
"""]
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
"""Khuyến nghị là đầu vào cho Project Owner. Các bản dịch là **Inference**; dẫn chứng chứng minh **nghĩa**, không chứng minh cách chọn từ tiếng Việt. “Chuyển từ Pending sang Draft” cũng chỉ là khuyến nghị, chưa được thực hiện.

## Quyết định cần Project Owner

1. **Commoners:** Bình dân / Thường dân / Thứ dân.
2. **Overlord:** Tông chủ / Chủ quốc / Bá chủ.
3. **Personal Union:** đổi sang “Liên hiệp cá nhân” hay giữ “Liên minh cá nhân”.
4. **Opinion:** đổi sang “Thiện cảm”.
5. **Clergy và Cleric:** “Tăng lữ” cho Estate, “Giáo sĩ” cho Pop.
6. **Proximity:** Độ tiếp cận / Độ gần / Độ liên thông.
7. **Regiment:** chấp nhận “Trung đoàn” hay chọn từ mang tính lịch sử hơn.
8. **Bản Việt hiện có:** xác nhận không dùng làm chuẩn, và có mở đợt rà soát thuật ngữ riêng hay không.

## Khuyến nghị theo thuật ngữ
"""]
for g, l in GROUPS:
    r_.append(f"\n### {g}\n\n| Thuật ngữ | Khuyến nghị | Đề xuất | Lý do / đánh đổi | Căn cứ |\n|---|---|---|---|---|\n")
    for t in l:
        a, v, why = REC[t]
        ev = "; ".join(cite(t, s["sense_id"], 1) for s in SENSES if s["term"] == t and keys_of(t, s["sense_id"]))
        r_.append(f"| {t} | {a} | {v} | {why} | {ev} |\n")
(OUT / "GLOSSARY_REVIEW_RECOMMENDATIONS.md").write_text("".join(r_), encoding="utf-8")
