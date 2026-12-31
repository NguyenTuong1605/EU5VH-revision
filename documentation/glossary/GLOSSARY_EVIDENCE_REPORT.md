# EU5VH — Glossary Evidence Report (Pass 2)

> **Trạng thái: DRAFT — NOT APPROVED.** Không thuật ngữ nào được phê duyệt bởi tài liệu này.
## 1. Số liệu tổng hợp

| Chỉ tiêu | Giá trị |
|---|---:|
| Tệp nguồn trong phạm vi | 584 |
| Đọc thành công / thất bại | 584 / 0 |
| Entry đã phân tích | 253.404 |
| Dòng không phân tích được | 0 |
| Key trùng giữa các tệp | 0 |
| Entry liên quan (ít nhất một thuật ngữ) | 29.354 |
| Dòng concordance (entry × thuật ngữ) | 40.439 |
| Dòng đã rà soát ngữ nghĩa | 741 (1.8%) |

## 2. Phân bố theo lĩnh vực

| Lĩnh vực (suy theo tên tệp) | Dòng | Tỷ lệ |
|---|---:|---:|
| Khác / Chưa xác định | 14.769 | 36.5% |
| Giao diện và hệ thống chung | 12.437 | 30.8% |
| Chính trị và chính quyền | 5.050 | 12.5% |
| Ngoại giao và quan hệ quốc gia | 2.632 | 6.5% |
| Xã hội và đẳng cấp | 1.829 | 4.5% |
| Tôn giáo | 1.356 | 3.4% |
| Quân sự | 1.041 | 2.6% |
| Kinh tế và thương mại | 737 | 1.8% |
| Địa lý và lãnh thổ | 588 | 1.5% |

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
| `game_concept_ruler` | Ruler | Cái thước kẻ |
| `game_concept_pop` | Pop | Nhạc pop |
| `game_concept_estate` | Estate | Tài sản |
| `game_concept_faith` | Faith | Sự tin tưởng |
| `game_concept_levy` | Levy | Thuế |
| `tributary` | Tributary | nhánh sông |
| `game_concept_control` | Control | Điều khiển |

Đồng xuất hiện trên các entry đã dịch (chỉ là tín hiệu; không căn chỉnh từ):

| Hiện tượng | Số entry chứa / số entry đã dịch có từ tiếng Anh |
|---|---|
| “Region” → chứa “khu vực” (trùng với đề xuất cho Area) | 421/605 |
| “Area” → chứa “khu vực” | 441/500 |
| “Levy” → chứa “thuế” | 162/292 |
| “Tributary” → chứa “nhánh sông” | 15/41 |
| “Tributary” → chứa “chư hầu” (trùng Vassal) | 17/41 |
| “Power” → chứa “nguồn điện” | 33/2.029 |
| “Annex…” → chứa “phụ lục” | 9/195 |
| “Ruler” → chứa “thước” | 16/1.301 |
| “Pop” → chứa “nhạc pop” | 25/219 |

**Nguyên nhân gốc (giả thuyết, chưa xác minh quy trình dịch):** chuỗi ngắn được dịch máy tách rời khỏi ngữ cảnh, không có glossary ràng buộc. Nếu đúng, việc sửa từng chuỗi sẽ tái phát; cần glossary có nghĩa theo ngữ cảnh và Validator kiểm tra thuật ngữ cấm.

## 4. Thuật ngữ có nhiều ngữ cảnh

| Thuật ngữ | Số nghĩa đã thấy | Nghĩa (số dòng Tầng 2) |
|---|---:|---|
| State | 4 | `apparatus` (10), `polity` (9), `compound` (4), `condition` (2) |
| Subject | 4 | `dependency` (17), `people` (4), `topic` (2), `liable` (1) |
| Power | 4 | `political_prose` (19), `strength` (6), `estate_crown` (5), `great_power` (4) |
| Tributary | 3 | `subject_type` (10), `cống_attr` (4), `river` (1) |
| Integration | 3 | `general` (7), `annex_prose` (6), `location_status` (6) |
| Authority | 3 | `right_to_command` (14), `central_rule` (7), `named_score` (3) |
| Control | 3 | `general` (21), `controller` (5), `location_value` (4) |
| Industry | 3 | `trade_branch` (15), `promotion_system` (8), `diligence` (1) |
| Monarchy | 2 | `named_realm` (6), `government_type` (5) |
| Vassal | 2 | `subject_type` (15), `feudal_prose` (7) |
| Annexation | 2 | `absorb_subject` (13), `territorial` (6) |
| Location | 2 | `map_unit` (11), `generic` (3) |
| Area | 2 | `map_unit` (6), `generic` (6) |
| Region | 2 | `generic` (8), `map_unit` (3) |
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
| Proximity | 2 | `mechanic` (12), `general` (11) |
| Faith | 2 | `belief` (15), `religion_synonym` (6) |
| Core | 2 | `general` (13), `territorial_status` (13) |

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
