# EU5VH — Glossary Concordance (Evidence Pass 2)

> **Trạng thái: DRAFT — NOT APPROVED.** Không thuật ngữ nào được phê duyệt bởi tài liệu này.
## 1. Phương pháp khảo sát

```
584 tệp source/**/*.yml  @ a14427c
        │
        ▼
Tầng 1 — Chỉ mục (tự động, toàn bộ): 40.439 dòng = entry × thuật ngữ
        │
        ▼
Tầng 2 — Phán định (đọc ngữ cảnh, chọn lọc): 741 dòng
        │
        ▼
Báo cáo bằng chứng và Khuyến nghị (chỉ dựa trên Tầng 2 và số đếm Tầng 1)
```

**Tầng 1** khớp ba nguồn tín hiệu, ghi ở cột `match_types`:

| Giá trị | Ý nghĩa |
|---|---|
| `visible_word` | Từ tiếng Anh xuất hiện trong phần văn bản hiển thị |
| `concept_link` | Liên kết khái niệm, ví dụ `[subject\|e]` |
| `variable_ref` | Biến `$game_concept_…$` |
| `display_function` | Hàm hiển thị nhãn, ví dụ `ShowEstateTypeName('nobles_estate')` |
| `key_context` | Không khớp mẫu; gắn thủ công vì entry định nghĩa/mô tả thuật ngữ |

**Tầng 2** gồm các entry định nghĩa (đọc tối đa khoảng 520 ký tự đầu) và mẫu đại diện cho từng thuật ngữ (đọc trích đoạn khoảng 170 ký tự quanh từ khóa). Mẫu được chọn tất định theo băm của key, tối đa 2 entry mỗi tệp, bỏ `location_names`. Đây **không phải** mẫu thống kê: không được suy tỷ lệ các nghĩa từ số dòng Tầng 2.

Hệ quả: “exhaustive” chỉ đúng cho **việc tìm kiếm theo các mẫu trên**, không đúng cho việc diễn giải ngữ nghĩa.

**Không suy rộng thống kê:** Tầng 2 là mẫu chọn có chủ đích (định hướng theo thuật ngữ/tệp/nghĩa), không phải mẫu xác suất hay mẫu đại diện cho toàn bộ 40.439 dòng Tầng 1. Tỷ lệ bao phủ chỉ là số dòng đã đọc chia tổng dòng Tầng 1 của thuật ngữ, không phải độ chính xác hay tỷ lệ phân bố nghĩa trong nguồn. Số nghĩa đã nhận diện là cận dưới; có thể còn nghĩa chưa thấy. Muốn suy rộng thống kê phải định nghĩa trước phương pháp chọn mẫu (xác suất/phân tầng, khung mẫu, cỡ mẫu, seed, sai số).

Loại bằng chứng: **Direct** (văn bản định nghĩa/nhãn), **Contextual** (ngữ cảnh entry), **Structural** (key, quan hệ dữ liệu), **Inference** (suy luận). Cột `confidence` đo độ chắc của việc **xếp nghĩa**. Mọi **đề xuất tiếng Việt đều là Inference** của người khảo sát, kể cả khi dòng có Direct Evidence.

**Rà soát độc lập lần hai:** chưa thực hiện (0/741 dòng). `review_status = REVIEWED` chỉ là phán định ban đầu của một người khảo sát, không phải Confirmed hay Approved. Quy trình cho 7 cụm thuật ngữ nằm trong `GLOSSARY_REVIEW_RECOMMENDATIONS.md`.

## 2. Phạm vi và phiên bản nguồn

- Commit nguồn: `a14427c2652454f8aa5394ec22aa91163ed1184b` (commit ghi trong Source Evidence Register).
- Phiên bản 1.4.10: theo ghi nhận của tài liệu dự án; đợt này không tự xác minh được từ một metadata phiên bản.
- 584/584 tệp đọc thành công; 253.404 entry; manifest kèm SHA-256 tại `scripts/glossary/source_manifest.csv`.
- Cột `vietnamese_reference` lấy từ `Europa Universalis V Viet hoa/` cùng commit (517/584 tệp có bản tương ứng). Đây là **tham chiếu**, không phải bằng chứng nghĩa.
- `GLOSSARY_CONCORDANCE.csv`: 36.146.410 bytes (~36.15 MB; 34.47 MiB), SHA-256 `7454575ac7f5227f950ce287a11211949927bb1c216589278f1f388c07c8771f`. Phương án phân phối: xem `GLOSSARY_EVIDENCE_REPORT.md` mục 6; PR này giữ nguyên CSV trong Git.

### Cấu trúc CSV

`term, term_scope, source_file, source_line, localization_key, english_text, vietnamese_reference, match_types, matched_forms, variables, domain, review_status, sense_id, concept, relation_note, vietnamese_proposal, evidence_type, confidence, limitation_note`

Dòng `INDEX_ONLY` để trống các cột phán định. `domain` được suy từ tên tệp/thư mục (Contextual), không từ nội dung.

## 3. Danh sách thuật ngữ đã khảo sát

Thống kê theo từng thuật ngữ: tổng dòng Tầng 1, số dòng đã rà soát ngữ nghĩa, tỷ lệ bao phủ, số nghĩa đã nhận diện, mức độ tin cậy (Cao/Trung bình), số trường hợp cần rà soát độc lập. **Cần rà soát độc lập** = số dòng đã rà soát không đạt đồng thời bằng chứng `Direct` và tin cậy `Cao` (tức là chưa phải bằng chứng định nghĩa trực tiếp, chắc chắn); 111 dòng Direct + Cao vẫn nằm trong mẫu rà soát theo cụm, không được coi là miễn kiểm tra. **Chưa có dòng nào được rà soát độc lập.**

### Chính trị và chính quyền

| Thuật ngữ | Phạm vi | Dòng Tầng 1 | Đã rà soát | Bao phủ | Số nghĩa | Tin cậy (Cao/TB) | Cần rà soát độc lập | Số tệp | Có từ hiển thị |
|---|---|---:|---:|---:|---:|---|---:|---:|---:|
| Country | Glossary/Queue | 5.950 | 7 | 0.12% | 1 | 7 / 0 | 5 | 300 | 3.151 |
| Nation | liên quan | 1.036 | 8 | 0.77% | 1 | 0 / 8 | 8 | 199 | 1.019 |
| State | Glossary/Queue | 2.063 | 25 | 1.21% | 4 | 6 / 19 | 25 | 252 | 2.063 |
| Ruler | Glossary/Queue | 1.887 | 11 | 0.58% | 1 | 11 / 0 | 7 | 250 | 1.548 |
| Monarch | Glossary/Queue | 211 | 10 | 4.74% | 1 | 2 / 8 | 10 | 77 | 209 |
| Monarchy | Glossary/Queue | 196 | 11 | 5.61% | 2 | 5 / 6 | 9 | 43 | 127 |
| King | liên quan | 699 | 10 | 1.43% | 1 | 10 / 0 | 10 | 107 | 699 |

### Ngoại giao

| Thuật ngữ | Phạm vi | Dòng Tầng 1 | Đã rà soát | Bao phủ | Số nghĩa | Tin cậy (Cao/TB) | Cần rà soát độc lập | Số tệp | Có từ hiển thị |
|---|---|---:|---:|---:|---:|---|---:|---:|---:|
| Subject | Glossary/Queue | 1.606 | 24 | 1.49% | 4 | 20 / 4 | 18 | 202 | 1.083 |
| Vassal | Glossary/Queue | 200 | 22 | 11.00% | 2 | 15 / 7 | 20 | 63 | 157 |
| Tributary | Glossary/Queue | 85 | 15 | 17.65% | 3 | 11 / 4 | 13 | 31 | 53 |
| Overlord | liên quan | 512 | 9 | 1.76% | 1 | 9 / 0 | 7 | 70 | 232 |
| Personal Union | Glossary/Queue | 35 | 15 | 42.86% | 1 | 13 / 2 | 15 | 17 | 21 |
| Annexation | Glossary/Queue | 331 | 19 | 5.74% | 2 | 13 / 6 | 17 | 57 | 217 |
| Integration | Glossary/Queue | 368 | 19 | 5.16% | 3 | 3 / 16 | 16 | 92 | 291 |

### Địa lý và lãnh thổ

| Thuật ngữ | Phạm vi | Dòng Tầng 1 | Đã rà soát | Bao phủ | Số nghĩa | Tin cậy (Cao/TB) | Cần rà soát độc lập | Số tệp | Có từ hiển thị |
|---|---|---:|---:|---:|---:|---|---:|---:|---:|
| Location | Glossary/Queue | 3.144 | 14 | 0.45% | 2 | 11 / 3 | 12 | 215 | 979 |
| Province | Glossary/Queue | 1.003 | 14 | 1.40% | 1 | 9 / 5 | 12 | 161 | 625 |
| Area | Glossary/Queue | 735 | 12 | 1.63% | 2 | 6 / 6 | 10 | 175 | 553 |
| Region | Glossary/Queue | 819 | 11 | 1.34% | 2 | 2 / 9 | 9 | 177 | 735 |
| Core | Glossary/Queue | 316 | 26 | 8.23% | 2 | 13 / 13 | 22 | 85 | 204 |

### Dân cư và đẳng cấp

| Thuật ngữ | Phạm vi | Dòng Tầng 1 | Đã rà soát | Bao phủ | Số nghĩa | Tin cậy (Cao/TB) | Cần rà soát độc lập | Số tệp | Có từ hiển thị |
|---|---|---:|---:|---:|---:|---|---:|---:|---:|
| Pop | Glossary/Queue | 1.183 | 12 | 1.01% | 1 | 12 / 0 | 10 | 161 | 272 |
| Population | Glossary/Queue | 1.002 | 10 | 1.00% | 1 | 10 / 0 | 8 | 167 | 793 |
| Pop Type / Social Class | liên quan | 72 | 6 | 8.33% | 1 | 6 / 0 | 4 | 25 | 30 |
| Estate | Glossary/Queue | 1.093 | 17 | 1.56% | 2 | 17 / 0 | 13 | 127 | 602 |
| Nobility | Glossary/Queue | 1.272 | 11 | 0.86% | 2 | 2 / 9 | 10 | 191 | 243 |
| Noble | liên quan | 780 | 15 | 1.92% | 2 | 4 / 11 | 12 | 147 | 672 |
| Clergy | Glossary/Queue | 793 | 12 | 1.51% | 2 | 1 / 11 | 11 | 160 | 186 |
| Cleric | liên quan | 108 | 9 | 8.33% | 2 | 1 / 8 | 8 | 45 | 57 |
| Burghers | Glossary/Queue | 661 | 14 | 2.12% | 1 | 14 / 0 | 10 | 150 | 122 |
| Commoners | Glossary/Queue | 438 | 32 | 7.31% | 2 | 2 / 30 | 30 | 116 | 70 |
| Peasants | Glossary/Queue | 451 | 22 | 4.88% | 2 | 3 / 19 | 19 | 109 | 320 |

### Quân sự

| Thuật ngữ | Phạm vi | Dòng Tầng 1 | Đã rà soát | Bao phủ | Số nghĩa | Tin cậy (Cao/TB) | Cần rà soát độc lập | Số tệp | Có từ hiển thị |
|---|---|---:|---:|---:|---:|---|---:|---:|---:|
| Levy | Glossary/Queue | 715 | 17 | 2.38% | 2 | 17 / 0 | 12 | 70 | 404 |
| Regiment | Glossary/Queue | 397 | 12 | 3.02% | 1 | 12 / 0 | 10 | 41 | 170 |
| Standing Army | Glossary/Queue | 57 | 10 | 17.54% | 1 | 10 / 0 | 8 | 18 | 55 |
| Regular Army | liên quan | 17 | 11 | 64.71% | 1 | 11 / 0 | 7 | 6 | 11 |

### Chỉ số và quan hệ

| Thuật ngữ | Phạm vi | Dòng Tầng 1 | Đã rà soát | Bao phủ | Số nghĩa | Tin cậy (Cao/TB) | Cần rà soát độc lập | Số tệp | Có từ hiển thị |
|---|---|---:|---:|---:|---:|---|---:|---:|---:|
| Stability | Glossary/Queue | 435 | 14 | 3.22% | 2 | 6 / 8 | 12 | 135 | 344 |
| Legitimacy | Glossary/Queue | 241 | 15 | 6.22% | 2 | 9 / 6 | 12 | 94 | 199 |
| Prestige | Glossary/Queue | 420 | 16 | 3.81% | 2 | 6 / 10 | 14 | 125 | 337 |
| Opinion | Glossary/Queue | 620 | 25 | 4.03% | 2 | 25 / 0 | 22 | 110 | 351 |
| Trust | liên quan | 413 | 14 | 3.39% | 2 | 5 / 9 | 11 | 135 | 298 |

### Quyền lực và quản trị

| Thuật ngữ | Phạm vi | Dòng Tầng 1 | Đã rà soát | Bao phủ | Số nghĩa | Tin cậy (Cao/TB) | Cần rà soát độc lập | Số tệp | Có từ hiển thị |
|---|---|---:|---:|---:|---:|---|---:|---:|---:|
| Authority | Glossary/Queue | 1.258 | 24 | 1.91% | 3 | 3 / 21 | 21 | 223 | 1.251 |
| Power | Glossary/Queue | 2.788 | 34 | 1.22% | 4 | 9 / 25 | 25 | 286 | 2.381 |
| Control | Glossary/Queue | 1.467 | 30 | 2.04% | 3 | 9 / 21 | 26 | 237 | 1.229 |
| Proximity | Glossary/Queue | 176 | 23 | 13.07% | 2 | 12 / 11 | 21 | 35 | 104 |

### Tôn giáo và kinh tế

| Thuật ngữ | Phạm vi | Dòng Tầng 1 | Đã rà soát | Bao phủ | Số nghĩa | Tin cậy (Cao/TB) | Cần rà soát độc lập | Số tệp | Có từ hiển thị |
|---|---|---:|---:|---:|---:|---|---:|---:|---:|
| Religion | liên quan | 1.042 | 9 | 0.86% | 1 | 9 / 0 | 6 | 125 | 586 |
| Faith | Glossary/Queue | 1.094 | 21 | 1.92% | 2 | 0 / 21 | 21 | 201 | 1.089 |
| Industry | Glossary/Queue | 250 | 24 | 9.60% | 3 | 8 / 16 | 22 | 60 | 250 |

**Tổng:** 46 thuật ngữ · 40.439 dòng Tầng 1 · 741 đã rà soát (1.83%) · 87 nghĩa đã nhận diện · Tin cậy Cao 389 / Trung bình 352 · Bằng chứng Direct 111 / Contextual 614 / Structural 16 · Cần rà soát độc lập 630 · Đã rà soát độc lập 0 · **TB = Trung bình; D/C/S = Direct/Contextual/Structural.**

## 4. Nhóm ngữ cảnh

| Lĩnh vực | Số dòng |
|---|---:|
| Khác / Chưa xác định | 14.769 |
| Giao diện và hệ thống chung | 12.437 |
| Chính trị và chính quyền | 5.050 |
| Ngoại giao và quan hệ quốc gia | 2.632 |
| Xã hội và đẳng cấp | 1.829 |
| Tôn giáo | 1.356 |
| Quân sự | 1.041 |
| Kinh tế và thương mại | 737 |
| Địa lý và lãnh thổ | 588 |

## 5. Bằng chứng tiêu biểu theo nghĩa

Mỗi nghĩa nêu một dẫn chứng; toàn bộ nằm trong CSV (`review_status = REVIEWED`).

### Chính trị và chính quyền

#### Country

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `polity` | Thực thể chính trị tham gia ngoại giao, có chính phủ, văn hóa và tôn giáo chính | Quốc gia | `game_concept_country_desc` · `source/game_concepts_l_english.yml` · Direct | A Country is a political entity that can participate in [diplomacy\|e]. It has a [government\|E], a [primary_culture\|e], and a [primary_religion\|e]. It may … |

#### Nation

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `polity_prose` | Cách gọi văn xuôi cho quốc gia/dân tộc | Quốc gia (hoặc Dân tộc theo ngữ cảnh) | `ai_cautious_desc` · `source/ai_personalities_l_english.yml` · Contextual | This nation is risk-averse and patient. It seeks diplomatic solutions first, avoids wars it cannot win decisively, and places a high value on stability over … |

#### State

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `polity` | Thực thể nhà nước / quốc gia nói chung | Nhà nước / Quốc gia | `hook_and_cod_wars.100.desc.e` · `source/events/disasters/hook_and_cod_wars_l_english.yml` · Contextual | Be it fate, divine intervention by [ROOT.GetCountry.GetReligion.GetGodName] or pure luck, but for reasons beyond the comprehension of man, both factions have … |
| `apparatus` | Bộ máy quyền lực / chính quyền trung ương | Nhà nước | `game_concept_integration_desc` · `source/game_concepts_l_english.yml` · Contextual | An Integrated [location\|e] has been properly incorporated into the State, and it is thus much easier to govern than a [conquered\|e] … |
| `condition` | Trạng thái, tình trạng | Tình trạng / Trạng thái | `standardized_relazioni_reform_desc` · `source/government_reforms_l_english.yml` · Contextual | The 'Relazioni' are the reports our ambassadors send to the government, detailing the political, financial, and social state of the countries they serve in. |
| `compound` | Thành phần của từ ghép (city-state, state religion, imperial states) | Theo từ ghép (thành bang, quốc giáo...) | `flavor_pap_holy_league.7.historical_info` · `source/events/DHE/flavor_pap_holy_league_l_english.yml` · Contextual | The Battle of Lepanto, fought on October 7, 1571, was a crucial naval engagement between the Holy League, a coalition of Christian states including Venice, … |

#### Ruler

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `office` | Nhân vật đứng đầu một Country, bất kể chính thể (trọn đời hoặc theo nhiệm kỳ) | Người cai trị | `game_concept_ruler_desc` · `source/game_concepts_l_english.yml` · Direct | Every [country\|E] may have a [character\|E] as its ruler. Depending on the [government_type\|e] they may rule for life, or for a set period of time, before … |

#### Monarch

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `office` | Người giữ ngôi vị quân chủ | Quân vương | `monarchy_desc` · `source/government_names_l_english.yml` · Structural | A $monarchy$ is a [government_type\|e] based upon the principle of undivided personal sovereignty, where the [ruler\|e] is the first among the elites. The … |

#### Monarchy

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `government_type` | Loại chính thể dựa trên chủ quyền cá nhân không phân chia | Chế độ quân chủ | `monarchy_desc` · `source/government_names_l_english.yml` · Direct | A $monarchy$ is a [government_type\|e] based upon the principle of undivided personal sovereignty, where the [ruler\|e] is the first among the elites. The … |
| `named_realm` | Một nền quân chủ / triều đình cụ thể | Nền quân chủ / Vương triều | `spa_visigothic_inheritance_desc` · `source/advances_l_english.yml` · Contextual | The Christian kingdoms of Iberia claim continuity with the unified Visigothic monarchy that ruled Hispania from Toledo until the Muslim conquest of 711. Our … |

#### King

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `title` | Tước hiệu vua của một nhân vật | Vua | `fuero_real_town_rights_desc` · `source/town_rights_l_english.yml` · Contextual | The $fuero_real_town_rights$ is a code devised by King Alfonso X of Castile to extend royal power throughout the municipalities of $CAS$. |

### Ngoại giao

#### Subject

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `dependency` | Country lệ thuộc một Overlord; quy tắc tùy Subject Type | Quốc gia phụ thuộc | `game_concept_subject_desc` · `source/game_concepts_l_english.yml` · Direct | A Subject is any [country\|e] that is subordinate to an [overlord\|E].\n\nIt typically has limitations on its [diplomacy\|e] in return for protection in a … |
| `people` | Thần dân của một người cai trị | Thần dân | `zabt_system_policy_desc` · `source/laws_and_policies_l_english.yml` · Contextual | It is in the best interest of our state to encourage economic productivity, while simultaneously keeping a constant watch over regional economies. However, we … |
| `topic` | Chủ đề, đối tượng được bàn tới | Chủ đề / Đề tài | `STATIC_MODIFIER_DESC_printing_boom` · `source/static_modifiers_l_english.yml` · Contextual | Having recently introduced the first native-language printing press with movable types, this country is seeing a deluge of new works being published, covering … |
| `liable` | 'subject to': phải chịu, tùy thuộc | Phải chịu / Tùy thuộc | `flavor_glh.3.desc_direct_appeal_to_khan` · `source/events/DHE/flavor_glh_l_english.yml` · Contextual | As a member of the [GetUniqueInternationalOrganization('tatar_yoke').GetName], the rulers of the principalities under our protection have traditionally been … |

#### Vassal

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `subject_type` | Loại Subject phổ biến nhất: quản lãnh thổ thay Overlord, nộp phí, theo chiến tranh | Chư hầu | `vassal_desc` · `source/subject_interactions_l_english.yml` · Direct | The most typical type of [subject\|e], a $vassal$ oversees its territory on behalf of its [overlord\|e], pays vassal fees, and joins the military campaigns of … |
| `feudal_prose` | Chư thần/lãnh chúa phụ thuộc theo nghĩa lịch sử | Chư hầu / Lãnh chúa phụ thuộc | `assizes_of_romania_policy_desc` · `source/laws_and_policies_l_english.yml` · Contextual | The $assizes_of_romania_policy$ codifies $french$ feudal law within the Latin East, establishing a rigid hierarchy between the rulers and their vassal lords. … |

#### Tributary

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `subject_type` | Loại Subject phải nộp cống định kỳ, giữ nhiều quyền tự chủ hơn Vassal | Nước triều cống | `tributary_desc` · `source/subject_interactions_l_english.yml` · Direct | A tributary is a country that is forced to pay a periodic tribute to their [overlord\|e] in the form of [gold\|e], [manpower\|e], and [sailors\|e], and it is … |
| `cống_attr` | Tính từ: thuộc việc triều cống | (thuộc) triều cống | `subject_income_revolutions_advance_desc` · `source/advances_l_english.yml` · Contextual | The world around us is undergoing tremendous change in all sectors. We can capitalize on this instability by formalizing tributary arrangements with subject … |
| `river` | Phụ lưu của sông | Phụ lưu | `central_african_group_desc` · `source/culture_groups_l_english.yml` · Contextual | The peoples of Central Africa inhabit the vast Congo Basin and surrounding highlands, speaking languages of the Adamawa, Ubangian, and related families. Their … |

#### Overlord

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `superior` | Country có một hay nhiều Subject; có thể lồng nhiều tầng | Tông chủ (Nước tông chủ) | `game_concept_overlord_desc` · `source/game_concepts_l_english.yml` · Direct | An Overlord is a [country\|e] that has any number of [subjects\|E] as its subordinates.\n\nIn return for protecting each [subject] in [wars\|e], it typically … |

#### Personal Union

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `shared_ruler` | Liên hiệp do các Country có chung người cai trị | Liên hiệp cá nhân | `NOR_scenario_desc` · `source/player_profiling_l_english.yml` · Contextual | Being in Personal Union with Sweden, the Kingdom of #W Norway#! faces a new and challenging period. Along its fjords and valleys, the vast national resources, … |

#### Annexation

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `absorb_subject` | Overlord tiếp quản hoàn toàn Subject; Subject ngừng tồn tại | Sáp nhập | `game_concept_annexation_desc` · `source/game_concepts_l_english.yml` · Direct | When an [overlord\|e] completely takes over one of its [subjects\|e].\n\nThe [overlord] will gain all of the [subject]'s [owned\|e] [locations\|e], [cores\|e], … |
| `territorial` | Thôn tính/sáp nhập lãnh thổ hay quốc gia nói chung | Sáp nhập / Thôn tính | `rtr_demand_complete_annexation_desc` · `source/offer_peace_l_english.yml` · Contextual | Only under one banner can $china$ return to peace! Fully annexes the target [country\|e] and integrates all their territories — no occupation required. |

#### Integration

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `location_status` | Đưa Location bị chinh phục vào bộ máy quản lý (trạng thái Integrated) | Hợp nhất | `game_concept_integration_desc` · `source/game_concepts_l_english.yml` · Direct | An Integrated [location\|e] has been properly incorporated into the State, and it is thus much easier to govern than a [conquered\|e] … |
| `annex_prose` | Văn xuôi dùng 'integration' để chỉ việc sáp nhập một thực thể | Sáp nhập | `rtr_demand_complete_annexation_desc` · `source/offer_peace_l_english.yml` · Contextual | Only under one banner can $china$ return to peace! Fully annexes the target [country\|e] and integrates all their territories — no occupation required. |
| `general` | Hòa nhập/kết hợp theo nghĩa thông thường | Hội nhập / Tích hợp / Kết hợp | `par_the_opera_obsession_desc` · `source/advances_l_english.yml` · Contextual | Parma will be transformed into a laboratory for theatrical wonder, culminating in the construction of the first permanent proscenium theater. By establishing … |

### Địa lý và lãnh thổ

#### Location

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `map_unit` | Đơn vị đất nhỏ nhất, thuộc một Province | Địa điểm | `game_concept_location_desc` · `source/game_concepts_l_english.yml` · Direct | The smallest unit of land, and part of a [province\|e]. Its base characteristics are defined by [topography\|e], [vegetation\|e], and [climate\|e]. It may also … |
| `generic` | Nơi chốn/địa điểm nói chung | Nơi / Địa điểm | `plantation_buildings_advance_desc` · `source/advances_l_english.yml` · Contextual | The mild climate and abundant fertile lands of the New World make the Colonies the ideal location for producing very profitable crops like $sugar$ and … |

#### Province

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `map_unit` | Nhóm Location cùng chủ sở hữu; đơn vị chia lương thực và trưng quân | Tỉnh | `game_concept_province_desc` · `source/game_concepts_l_english.yml` · Direct | A province is a group of [locations\|e] [owned\|e] by the same [country\|e]. The province shares and distributes [food\|e] between its locations, and … |

#### Area

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `map_unit` | Nhóm Province, thuộc một Region | Khu vực | `game_concept_area_desc` · `source/game_concepts_l_english.yml` · Direct | An Area is a group of [provinces\|e], and is part of a [region\|e]. |
| `generic` | Vùng/nơi/lĩnh vực theo nghĩa thông thường | Vùng / Nơi (tránh 'Khu vực' nếu dễ nhầm) | `lutheranism_events.10.desc` · `source/events/religion/lutheranism_events_l_english.yml` · Contextual | There are still those, especially in the countryside, who oppose the State Church of [ROOT.GetCountry.GetLongName] and who long to return to the embrace of the … |

#### Region

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `map_unit` | Nhóm Area, thuộc một Subcontinent | Vùng | `game_concept_region_desc` · `source/game_concepts_l_english.yml` · Direct | A Region is a group of [areas\|e] that is part of a [sub_continent\|e]. [ShowRegionName('scandinavian_region')] would be an example of a Region. |
| `generic` | Vùng đất nói chung | Vùng / Miền | `vivaro_alpine_drailles_desc` · `source/advances_l_english.yml` · Contextual | The ancient seasonal routes that shepherds use to move their flocks between highland summer pastures and lowland winter grazing, the #italic drailles#!, are … |

#### Core

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `territorial_status` | Location là phần không tách rời của một Country | Lãnh thổ cốt lõi | `game_concept_core_desc` · `source/game_concepts_l_english.yml` · Direct | A [location\|e] that is a Core of a [country\|e] is the integral part of that [country].\nIf that [location] is ever lost in a [war\|e], it is easy to … |
| `general` | Nòng cốt, trọng tâm, cốt lõi (không phải lãnh thổ) | Nòng cốt / Cốt lõi | `ira_the_qizilbash_desc` · `source/advances_l_english.yml` · Contextual | The #italic $qizilbash$#! - the Red Heads - are a Shia military movement founded by the Ṣafawiyya. Guided by their religious convictions and deep ties to … |

### Dân cư và đẳng cấp

#### Pop

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `pop_group` | Nhóm người cùng Pop Type, Religion và Culture | Nhóm dân cư | `game_concept_pop_desc` · `source/game_concepts_l_english.yml` · Direct | A Pop is a group of [people\|e] of the same [pop_type\|e], [religion\|e], and [culture\|e]. They have needs for various [goods\|e], and their … |

#### Population

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `total` | Tổng lượng Pop sống tại một Location (mở rộng: dân số nói chung) | Dân số | `game_concept_population_desc` · `source/game_concepts_l_english.yml` · Direct | The population of a [location\|e] is the total amount [pops\|e] living there. |

#### Pop Type / Social Class

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `pop_type` | Phân loại xã hội của Pop (hiển thị: 'Social Class') | Tầng lớp xã hội | `game_concept_pop_type_upper_desc` · `source/game_concepts_l_english.yml` · Contextual | Each [pop\|e] is defined to belonging to one of the social classes from below. |

#### Estate

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `interest_group` | Nhóm lợi ích đặc biệt có quyền lực chính trị, mức hài lòng và đặc quyền | Đẳng cấp | `game_concept_estate_desc` · `source/game_concepts_l_english.yml` · Direct | Special interest groups within a [country_with_icon\|e], Estates have [estate_power_with_icon\|e] representing their political strength within government, … |
| `property` | Điền trang, tài sản đất đai | Điền trang | `revised_geoponika_hippiatrika_desc` · `source/government_reforms_l_english.yml` · Contextual | The old #italic Geoponika#! and #italic Hippiatrika#! gather the agricultural wisdom of antiquity into two great volumes - one on the fields and orchards, the … |

#### Nobility

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `estate` | Tên hiển thị của Estate quý tộc | Quý tộc (Đẳng cấp Quý tộc khi cần phân biệt) | `award_knighthood_from_order_desc` · `source/religious_orders_l_english.yml` · Contextual | Have a military order that holds a presence in our lands invest members of our nobility as sworn knights. Raises #high Nobility#! satisfaction, at the cost of … |
| `group_prose` | Giới quý tộc nói chung | Giới quý tộc | `noble_villa_desc` · `source/buildings_l_english.yml` · Contextual | Nobility pride themselves with being separated from and above the normal rabble. As such, they enjoy having residences far away from major urban areas, but … |

#### Noble

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `pop_type` | Pop Type quý tộc | Quý tộc | `nobles_desc` · `source/pops_l_english.yml` · Direct | These represent the rich and powerful, with a lineage that can not be doubted. This is the [pops\|e] that provide the main [characters\|e] to lead the … |
| `person_adj` | Một người quý tộc / tính từ 'quý tộc' | (người) quý tộc / quý phái | `imperial_court_desc` · `source/religion_l_english.yml` · Contextual | The Imperial Court consists of the members of the Imperial Family and accompanying Kuge, or noble families. They preserve the inviolability of the Emperor and … |

#### Clergy

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `estate` | Tên hiển thị của Estate tăng lữ | Tăng lữ | `clergy_estate` · `source/estate_l_english.yml` · Direct | Clergy |
| `group_prose` | Giới giáo sĩ nói chung (kể cả Pop) | Giới tăng lữ / Giáo sĩ | `clergy_desc` · `source/pops_l_english.yml` · Contextual | The spiritual leaders of our [country\|e], the clergy [pops\|e] constitute the group that keeps our religious traditions in check and educates our people in … |

#### Cleric

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `pop_type` | Pop Type giáo sĩ | Giáo sĩ | `clergy` · `source/pops_l_english.yml` · Direct | Clerics |
| `person` | Một giáo sĩ cá nhân | Giáo sĩ | `dreams_of_the_orchard_desc` · `source/artists_l_english.yml` · Contextual | It is a tale with an underlying satirical tone with a King and the Pope as looming figures. In the tale, the King and the Pope decide to engage in a debate … |

#### Burghers

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `estate_and_pop` | Tầng lớp thương nhân, thợ thủ công đô thị (cả Estate lẫn Pop Type) | Thị dân | `burghers_estate_desc` · `source/estate_l_english.yml` · Direct | This estate represents the commercial class of our country, including artisans, merchants, and traders. Their traditional responsibility is to maintain and … |

#### Commoners

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `estate` | Tên hiển thị của Estate tầng đáy xã hội (key nội bộ peasants_estate) | Bình dân | `peasants_estate_desc` · `source/estate_l_english.yml` · Direct | This is the estate which represents the population at the lowest tier of society. Frequently a class given little to no prestige or power, the common folk … |
| `social_prose` | Thường dân, người không thuộc quý tộc | Thường dân / Dân thường | `sumo_desc` · `source/advances_l_english.yml` · Contextual | Derived from an ancient agricultural ritual, in which dances served as prayers for a good harvest, the practice of $sumo$ has escaped the confines of the court … |

#### Peasants

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `pop_type` | Pop Type dân thường, phần lớn làm nông tự cấp | Nông dân | `peasants_desc` · `source/pops_l_english.yml` · Direct | These represent the common people over whom we rule. Most of them live on subsistence farming, or in our villages. |
| `social_prose` | Nông dân theo nghĩa lịch sử | Nông dân | `mol_the_great_military_reforms_desc` · `source/advances_l_english.yml` · Contextual | To counter the numbers of our enemies, we have reorganized our army into the #italic Oastea Mare#! (The Great Army). By granting land to the #italic Răzeși#! … |

### Quân sự

#### Levy

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `unit` | Đơn vị quân do Pop cung cấp khi được gọi (Army/Naval Levy) | Quân trưng tập | `game_concept_levy_desc` · `source/game_concepts_l_english.yml` · Direct | A levy is a military unit that a [pop\|e] will raise when called. It is either an [army_levy\|e] or a [navy_levy\|e]. |
| `tax_prose` | Đánh thuế / thu (động từ 'levy') | Đánh thuế / Thu | `flavor_kor.26.historical_info` · `source/events/DHE/flavor_kor_l_english.yml` · Contextual | The Korean economy was in a very bad shape by the 17th century and to rectify this state Chief State Councilor Yi Won-ik gradually introduced previously … |

#### Regiment

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `unit` | Đơn vị cấu thành Army; thuộc levy, mercenary hoặc regular | Trung đoàn | `game_concept_regiment_desc` · `source/game_concepts_l_english.yml` · Direct | A regiment is the building block of an [army\|e]. Each has a [maximum_strength\|e] of [manpower\|e] and is of a specified [unit_type\|e]. They can either be an … |

#### Standing Army

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `permanent_force` | Lực lượng thường trực do Regular Regiment hợp thành | Quân thường trực | `game_concept_regular_regiment_desc` · `source/game_concepts_l_english.yml` · Direct | Regular Regiments are recruited manually by a [country\|e] using most commonly [manpower\|e] and [gold\|e]. These form the standing [armies\|e], and are rather … |

#### Regular Army

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `permanent_force` | Quân đội thường trực của một Country, không tính Levy | Quân đội chính quy | `game_concept_regular_army_desc` · `source/game_concepts_l_english.yml` · Direct | Refers to the standing [army\|e] that a [country\|e] has, excluding [levies\|e]. |

### Chỉ số và quan hệ

#### Stability

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `mechanic` | Chỉ số hòa bình nội bộ của Country (âm: hỗn loạn; dương: yên ổn) | Ổn định | `game_concept_stability_desc` · `source/game_concepts_l_english.yml` · Direct | The stability is a measure of the internal peace of a [country\|e]. If it is negative, then it represents turmoil, and if it is positive, tranquility. Over … |
| `general` | Sự ổn định nói chung | Sự ổn định | `cth_sufet_rule_desc` · `source/advances_l_english.yml` · Contextual | Ancient Carthage was governed by two annually elected #italic Šūfeṭīm#! (sufetes) drawn from the great merchant families and accountable to a senate of three … |

#### Legitimacy

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `mechanic` | Mức độ sự cai trị được dân và các đẳng cấp chấp nhận | Chính danh | `game_concept_legitimacy_desc` · `source/game_concepts_l_english.yml` · Direct | Legitimacy is a measure of how accepted the governance is by the population and estates in their [country\|e]. It is very much a prerequisite for running a … |
| `general` | Tính chính đáng của một yêu sách/người | Tính chính danh | `byz_porphyrogennetos_court_policy_desc` · `source/laws_and_policies_l_english.yml` · Contextual | An emperor born in the sacred Purple Chamber of the Great Palace carries an aura of legitimacy unmatched by any rival. Our court ceremony, codified in the … |

#### Prestige

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `mechanic` | Mức độ một Country được coi trọng; ảnh hưởng văn hóa và ngoại giao | Uy tín | `game_concept_prestige_desc` · `source/game_concepts_l_english.yml` · Direct | The prestige of a [country\|e] is how well seen that country is. The [cultural_influence\|e] of its [primary_culture\|e] is increased by it, and it makes it … |
| `general` | Danh tiếng/vẻ danh giá nói chung | Uy tín / Danh tiếng | `mll_escola_cartografica_desc` · `source/advances_l_english.yml` · Contextual | Our #italic Escola Cartogràfica Mallorquina#! gathers Jewish and Christian map makers around the Cresques family of Palma (Abraham and his son Jafudà) who … |

#### Opinion

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `relation_score` | Mức một Country (hoặc nhóm) thích/ghét đối tượng khác | Thiện cảm | `game_concept_opinion_desc` · `source/game_concepts_l_english.yml` · Direct | This is how much a [country\|e] likes or dislikes another [country]. The difference between [trust\|e] and opinion is that a high opinion will stop a [country] … |
| `viewpoint` | Ý kiến, quan điểm của người | Ý kiến / Quan điểm | `ajj_islamic_absorption_desc` · `source/advances_l_english.yml` · Contextual | Our absorption of Islamic doctrine, through the Ghat-based ulema, the visiting Mālikī jurists from the Maghreb, and the Tassili-region pilgrim scholars who … |

#### Trust

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `relation_score` | Khả năng tin rằng bên kia sẽ hành xử trung thực | Tin cậy | `game_concept_trust_desc` · `source/game_concepts_l_english.yml` · Direct | Trust represents how likely one [country\|e] finds it that another [country] will act honorably towards them.\nWhether friend or foe, Trust is a crucial … |
| `general` | Lòng tin / đáng tin nói chung | Lòng tin / Tin cẩn | `institute_governmental_purges_desc` · `source/situations_l_english.yml` · Contextual | We cannot trust anyone! Spies and cutthroats hide behind every corner, and those we once thought trustworthy now seek to destroy us from within. In order to … |

### Quyền lực và quản trị

#### Authority

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `named_score` | Chỉ số có tên riêng (vd Papal Authority) | Quyền uy (Quyền uy Giáo hoàng) | `game_concept_papal_authority_desc` · `source/game_concepts_l_english.yml` · Direct | Papal Authority is a measure of how respected and acknowledged the [pope\|e] is. It is an [international_organization_variable\|e] of the … |
| `central_rule` | Chính quyền / quyền cai trị | Chính quyền / Quyền cai trị | `reduced_from_military_obligations_desc` · `source/estate_l_english.yml` · Contextual | In exchange for their loyalty to our central authority, we can reduce or do away with military obligations for those who embrace a life of faith in the arms of … |
| `right_to_command` | Thẩm quyền, uy quyền đối với người/vùng | Thẩm quyền / Uy quyền | `dop_office_of_the_eristavi_desc` · `source/laws_and_policies_l_english.yml` · Contextual | One of the most influential cornerstones of our administration, the title of #italic Eristavi#! is granted to powerful noble families, allowing them the … |

#### Power

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `estate_crown` | Quyền lực chính trị của Estate/Crown | Quyền lực (đẳng cấp / vương quyền) | `game_concept_estate_power_desc` · `source/game_concepts_l_english.yml` · Direct | This is the power that an [estate\|e] has in a [country\|e]. It depends very much on the size of [population\|e] of the [pop_types\|e] that belong to the … |
| `great_power` | Cường quốc (quốc gia có hạng) | Cường quốc | `game_concept_great_power_desc` · `source/game_concepts_l_english.yml` · Direct | A [great_power] is a [country\|e] that has accumulated enough [great_power_points\|e] by dominating areas of high economic value to project its influence … |
| `strength` | Sức mạnh/năng lực (quân sự, hải quân, đối kháng) | Sức mạnh / Lực | `bucentaur_desc` · `source/artists_l_english.yml` · Contextual | The $bucentaur$ is the ornate ceremonial barge of $VEN_ADJ$ doges, symbolizing $VEN$'s sovereignty over the sea. Its lavish design showcases the city's … |
| `political_prose` | Quyền lực cai trị nói chung | Quyền lực | `zamindar_tax_privilege_desc` · `source/estate_l_english.yml` · Contextual | $mug_zamindar_system_desc$ In times of war, it is the right of the Zamindar to collect taxes to support our war efforts. Granting this privilege will greatly … |

#### Control

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `location_value` | Mức kiểm soát của chủ sở hữu trên Location (tối đa phụ thuộc Proximity) | Độ kiểm soát | `game_concept_control_desc` · `source/game_concepts_l_english.yml` · Direct | The control that the [owner\|e] of a [location\|e] has determines the [tax_base\|e], [army_levies\|e], and [navy_levies\|e] available in the [location]. It … |
| `controller` | Ai đang nắm/chiếm giữ một nơi (controller) | Kiểm soát / Chiếm giữ | `game_concept_location_desc` · `source/game_concepts_l_english.yml` · Structural | The smallest unit of land, and part of a [province\|e]. Its base characteristics are defined by [topography\|e], [vegetation\|e], and [climate\|e]. It may also … |
| `general` | Kiểm soát, chi phối, điều hành nói chung | Kiểm soát / Chi phối | `ENG_f_desc` · `source/formable_countries_l_english.yml` · Contextual | Trade has long been a foundation of English national policy. By extending our influence across borders and controlling its political development domestically, … |

#### Proximity

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `mechanic` | Độ gần về hành chính tới thủ đô; suy giảm theo địa hình/hạ tầng; quyết định Control tối đa | Độ tiếp cận | `game_concept_proximity_desc` · `source/game_concepts_l_english.yml` · Direct | The Proximity of a [location_with_icon\|e] measures how close it is to the [capital_with_icon\|e] of its [owner\|e], and it determines how much … |
| `general` | Sự gần gũi (địa lý/quan hệ) | Sự gần gũi / Kề cận | `trading_links_desc` · `source/advances_l_english.yml` · Contextual | Our country has been a crossroads of trade since ancient times. Our proximity to $india$ and $china$ has allowed trade to flow through our lands, and with it … |

### Tôn giáo và kinh tế

#### Religion

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `mechanic` | Hệ tín ngưỡng thuộc một Religion Group | Tôn giáo | `game_concept_religion_desc` · `source/game_concepts_l_english.yml` · Direct | A Religion is any system of beliefs that belongs to a [religion_group\|e]. Every [person\|e] has a Religion (and may be [converted\|e] to a different one), and … |

#### Faith

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `religion_synonym` | Một tôn giáo cụ thể (tín đồ, cộng đồng) | Tôn giáo / Tín ngưỡng | `western_schism.1300.a.tt` · `source/events/situations/western_schism_events_l_english.yml` · Contextual | Every member of the [THIS.GetReligion.GetName] faith changes their opinion of [ROOT.GetCountry.GetName] by [ShowBiasValue('schism_called_council')\|+=0] |
| `belief` | Đức tin, niềm tin của con người | Đức tin | `fortified_towns_desc` · `source/advances_l_english.yml` · Contextual | Through the ravages of the $hussite_wars$, and in an effort to safeguard our faith and people, we funded many fortified towns. Since then, we have gained great … |

#### Industry

| Nghĩa | Khái niệm | Đề xuất (Draft) | Dẫn chứng | Trích nguyên văn |
|---|---|---|---|---|
| `promotion_system` | Ngành sản xuất được khuyến khích trong một Area (Industry Promotion) | Ngành sản xuất | `game_concept_industry_promotion_desc` · `source/industry_types_l_english.yml` · Direct | An Industry Promotion dedicates one [area\|e] to a single branch of industry. Each industry covers a set of [goods\|e]: promoting it raises the [output\|e] of … |
| `trade_branch` | Một ngành nghề/ngành kinh tế lịch sử | Ngành / Nghề | `bur_rich_soil_of_burgundy_desc` · `source/advances_l_english.yml` · Contextual | The lands of $BUR$ are well-suited to growing plants and herding animals. Grapes are particularly apt for local growing conditions. With skilled cultivation, … |
| `diligence` | Sự cần cù | Sự cần mẫn | `iberian_culture.9.desc` · `source/events/culture/culture_iberian_events_l_english.yml` · Contextual | The Mudéjar quarter of [target_location.GetName] has been flourishing, attracting many craftsmen and merchants whose industry has brought new prosperity to the … |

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
| Ruler / Monarch | `game_concept_ruler` (game_concepts) — `game_concept_monarch` (game_concepts) |
| Subject / Vassal / Tributary | `game_concept_subject` (game_concepts) — `vassal` (subject_interactions) — `tributary` (subject_interactions) |
| Annexation / Integration | `game_concept_annexation` (game_concepts) — `game_concept_integration` (game_concepts) |
| Pop / Population | `game_concept_pop` (game_concepts) — `game_concept_population` (game_concepts) |
| Commoners / Peasants | `peasants_estate` (estate) — `peasants` (pops) |
| Levy / Standing Army | `game_concept_levy` (game_concepts) — `game_concept_regular_regiment_desc` (game_concepts) |
| Control / Proximity | `game_concept_control` (game_concepts) — `game_concept_proximity` (game_concepts) |
| Opinion / Trust | `game_concept_opinion` (game_concepts) — `game_concept_trust` (game_concepts) |

## 7. Các trường hợp chưa đủ bằng chứng

| Mục | Thiếu gì |
|---|---|
| Faith và Religion | Faith không có `_desc` riêng; quan hệ alias là suy luận, cần dữ liệu concept (không nằm trong localization). |
| Nation | Có nhãn, không có mô tả. |
| Personal Union | Không có `_desc` riêng; cơ chế kế vị chưa đối chiếu với script game. |
| Authority, Power | Mẫu quá nhỏ so với số lần xuất hiện; có thể còn nghĩa hoặc chỉ số chưa thấy. |
| Domain “Khác / Chưa xác định” | Tên tệp không đủ để phân lĩnh vực; cần đọc từng entry. |
| Cơ chế số học | Localization không xác nhận công thức; cần tệp script của game (ngoài phạm vi). |

## 8. Mô hình đa nghĩa (tóm tắt)

Chi tiết đầy đủ và đối chiếu `EU5VH-DATA-001`: xem `GLOSSARY_SEMANTIC_MODEL.md`.

- **Lexeme ≠ Concept.** `State` (Lexeme, mặt chữ tiếng Anh) không phải một khái niệm; nó hiện thực nhiều Sense/Concept khác nhau: `polity`, `apparatus`, `condition`, `compound`.
- **Một Lexeme có nhiều Sense/Concept.** Mỗi Sense có một Term tiếng Việt riêng (`senses.tsv`), được đề xuất theo ngữ cảnh; các bản dịch vẫn là Draft/Inference, chưa Approved.
- **TermBinding** gắn một đoạn/entry với Concept + Term kèm điều kiện ngữ cảnh (key, `match_types`, domain, câu chữ xung quanh); trạng thái ban đầu là Suggested/initial, chỉ Confirmed sau quy trình rà soát độc lập, và không tự động Approved.
- **Approved chỉ áp dụng cho một đơn vị thuật ngữ/nghĩa cụ thể** (Concept + locale + dạng từ, gắn revision nguồn cụ thể), không áp dụng cho toàn bộ Lexeme và không tự động lan sang nghĩa khác. Hiện **0 thuật ngữ Approved**.

Các Lexeme có nhiều nghĩa đã nhận diện ở Tầng 2 (30/46 thuật ngữ; số nghĩa là số sense đã nhận diện, không phải tổng số nghĩa tồn tại):

| Lexeme | Số nghĩa | Nghĩa (số dòng Tầng 2) |
|---|---:|---|
| State | 4 | `apparatus` (10), `polity` (9), `compound` (4), `condition` (2) |
| Monarchy | 2 | `named_realm` (6), `government_type` (5) |
| Subject | 4 | `dependency` (17), `people` (4), `topic` (2), `liable` (1) |
| Vassal | 2 | `subject_type` (15), `feudal_prose` (7) |
| Tributary | 3 | `subject_type` (10), `cống_attr` (4), `river` (1) |
| Annexation | 2 | `absorb_subject` (13), `territorial` (6) |
| Integration | 3 | `general` (7), `annex_prose` (6), `location_status` (6) |
| Location | 2 | `map_unit` (11), `generic` (3) |
| Area | 2 | `map_unit` (6), `generic` (6) |
| Region | 2 | `generic` (8), `map_unit` (3) |
| Core | 2 | `general` (13), `territorial_status` (13) |
| Estate | 2 | `interest_group` (14), `property` (3) |
| Nobility | 2 | `group_prose` (9), `estate` (2) |
| Noble | 2 | `person_adj` (11), `pop_type` (4) |
| Clergy | 2 | `group_prose` (11), `estate` (1) |
| Cleric | 2 | `person` (8), `pop_type` (1) |
| Commoners | 2 | `social_prose` (23), `estate` (9) |
| Peasants | 2 | `social_prose` (13), `pop_type` (9) |
| Levy | 2 | `unit` (16), `tax_prose` (1) |
| Stability | 2 | `general` (8), `mechanic` (6) |
| Legitimacy | 2 | `mechanic` (9), `general` (6) |
| Prestige | 2 | `general` (10), `mechanic` (6) |
| Opinion | 2 | `relation_score` (21), `viewpoint` (4) |
| Trust | 2 | `general` (9), `relation_score` (5) |
| Authority | 3 | `right_to_command` (14), `central_rule` (7), `named_score` (3) |
| Power | 4 | `political_prose` (19), `strength` (6), `estate_crown` (5), `great_power` (4) |
| Control | 3 | `general` (21), `controller` (5), `location_value` (4) |
| Proximity | 2 | `mechanic` (12), `general` (11) |
| Faith | 2 | `belief` (15), `religion_synonym` (6) |
| Industry | 3 | `trade_branch` (15), `promotion_system` (8), `diligence` (1) |

## 9. Rà soát độc lập lần hai theo cụm

Chưa thực hiện: **0/741** dòng đã được rà soát độc lập; **630** dòng cần rà soát độc lập theo tiêu chí ưu tiên. Bảy cụm được đề xuất trong `GLOSSARY_REVIEW_RECOMMENDATIONS.md` (quy trình, biểu mẫu, thứ tự ưu tiên, câu hỏi trọng tâm):

| Cụm | Đã rà soát ban đầu | Cần rà soát độc lập | Đã rà soát độc lập |
|---|---:|---:|---:|
| Subject / Vassal / Tributary / Overlord | 70 | 58 | 0 |
| Country / State / Nation | 40 | 38 | 0 |
| Estate / Commoners / Peasants / Pop Type | 77 | 66 | 0 |
| Levy / Regiment / Standing Army | 39 | 30 | 0 |
| Control / Proximity | 53 | 47 | 0 |
| Opinion / Trust | 39 | 33 | 0 |
| Annexation / Integration | 38 | 33 | 0 |

## 10. Tái liệu liên quan

- `GLOSSARY_SEMANTIC_MODEL.md` — mô hình đa nghĩa và đối chiếu `EU5VH-DATA-001` (DRAFT).
- `GLOSSARY_EVIDENCE_REPORT.md` — báo cáo tổng hợp, thống kê theo thuật ngữ, phân phối CSV, quyết định cần Project Owner.
- `GLOSSARY_REVIEW_RECOMMENDATIONS.md` — khuyến nghị thuật ngữ và quy trình rà soát độc lập theo 7 cụm.
