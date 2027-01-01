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
| Thuật ngữ khảo sát | 46 |
| Nghĩa định nghĩa trong `senses.tsv` | 87 |
| Nghĩa đã nhận diện qua dòng đã rà soát | 87 |
| Dòng concordance (entry × thuật ngữ) | 40.439 |
| Dòng đã rà soát ngữ nghĩa | 741 (1.8%) |
| — Tin cậy Cao / Trung bình | 389 / 352 |
| — Bằng chứng Direct / Contextual / Structural | 111 / 614 / 16 |
| Dòng cần rà soát độc lập (ưu tiên) | 630 |
| Dòng đã rà soát độc lập | 0 |
| Kích thước `GLOSSARY_CONCORDANCE.csv` | 36.146.410 bytes (~36.15 MB; 34.47 MiB) |

**Khung mẫu — không suy rộng thống kê:** Tầng 2 là mẫu **chọn có chủ đích** (định nghĩa/label và mẫu đại diện theo băm key, tối đa 2 entry/tệp, bỏ `location_names`), không phải mẫu xác suất hay mẫu đại diện cho toàn bộ 40.439 dòng Tầng 1. Tỷ lệ bao phủ theo từng thuật ngữ chỉ cho biết phần trăm dòng Tầng 1 đã đọc ngữ nghĩa; **không** phải độ chính xác, không phải tỷ lệ phân bố nghĩa trong nguồn và không được dùng để suy rộng cho nguồn đầy đủ. Số nghĩa đã nhận diện là cận dưới. Muốn kết luận thống kê phải có phương pháp chọn mẫu xác suất/phân tầng được định nghĩa trước (khung mẫu, đơn vị lấy mẫu, cỡ mẫu, seed, trọng số, sai số) hoặc rà soát toàn bộ.

**Định nghĩa “cần rà soát độc lập”:** dòng đã rà soát chưa đạt đồng thời `evidence_type = Direct` và `confidence = Cao` (tức dựa vào ngữ cảnh/cấu trúc hoặc có tin cậy Trung bình). Có 630/741 dòng như vậy; 111 dòng Direct + Cao vẫn thuộc mẫu rà soát theo cụm, không được miễn kiểm tra. Toàn bộ 741 phán định ban đầu đều do một người khảo sát và **chưa có dòng nào được rà soát độc lập**.

## 2. Thống kê theo thuật ngữ

Đủ 46 thuật ngữ, theo thứ tự nhóm. `TB` = Trung bình; `D/C/S` = Direct/Contextual/Structural. Cột “Cần rà soát độc lập” theo định nghĩa ở mục 1.

| Nhóm | Thuật ngữ | Dòng T1 | Đã rà soát | Bao phủ | Số nghĩa | Tin cậy (Cao/TB) | Bằng chứng (D/C/S) | Cần rà soát độc lập |
|---|---|---:|---:|---:|---:|---|---|---:|
| Chính trị và chính quyền | Country | 5.950 | 7 | 0.12% | 1 | 7 / 0 | 2 / 5 / 0 | 5 |
| Chính trị và chính quyền | Nation | 1.036 | 8 | 0.77% | 1 | 0 / 8 | 0 / 8 / 0 | 8 |
| Chính trị và chính quyền | State | 2.063 | 25 | 1.21% | 4 | 6 / 19 | 0 / 25 / 0 | 25 |
| Chính trị và chính quyền | Ruler | 1.887 | 11 | 0.58% | 1 | 11 / 0 | 4 / 7 / 0 | 7 |
| Chính trị và chính quyền | Monarch | 211 | 10 | 4.74% | 1 | 2 / 8 | 0 / 8 / 2 | 10 |
| Chính trị và chính quyền | Monarchy | 196 | 11 | 5.61% | 2 | 5 / 6 | 2 / 9 / 0 | 9 |
| Chính trị và chính quyền | King | 699 | 10 | 1.43% | 1 | 10 / 0 | 0 / 10 / 0 | 10 |
| Ngoại giao | Subject | 1.606 | 24 | 1.49% | 4 | 20 / 4 | 6 / 18 / 0 | 18 |
| Ngoại giao | Vassal | 200 | 22 | 11.00% | 2 | 15 / 7 | 2 / 20 / 0 | 20 |
| Ngoại giao | Tributary | 85 | 15 | 17.65% | 3 | 11 / 4 | 2 / 13 / 0 | 13 |
| Ngoại giao | Overlord | 512 | 9 | 1.76% | 1 | 9 / 0 | 2 / 7 / 0 | 7 |
| Ngoại giao | Personal Union | 35 | 15 | 42.86% | 1 | 13 / 2 | 0 / 13 / 2 | 15 |
| Ngoại giao | Annexation | 331 | 19 | 5.74% | 2 | 13 / 6 | 2 / 17 / 0 | 17 |
| Ngoại giao | Integration | 368 | 19 | 5.16% | 3 | 3 / 16 | 3 / 16 / 0 | 16 |
| Địa lý và lãnh thổ | Location | 3.144 | 14 | 0.45% | 2 | 11 / 3 | 2 / 12 / 0 | 12 |
| Địa lý và lãnh thổ | Province | 1.003 | 14 | 1.40% | 1 | 9 / 5 | 2 / 12 / 0 | 12 |
| Địa lý và lãnh thổ | Area | 735 | 12 | 1.63% | 2 | 6 / 6 | 2 / 10 / 0 | 10 |
| Địa lý và lãnh thổ | Region | 819 | 11 | 1.34% | 2 | 2 / 9 | 2 / 9 / 0 | 9 |
| Địa lý và lãnh thổ | Core | 316 | 26 | 8.23% | 2 | 13 / 13 | 4 / 22 / 0 | 22 |
| Dân cư và đẳng cấp | Pop | 1.183 | 12 | 1.01% | 1 | 12 / 0 | 2 / 10 / 0 | 10 |
| Dân cư và đẳng cấp | Population | 1.002 | 10 | 1.00% | 1 | 10 / 0 | 2 / 8 / 0 | 8 |
| Dân cư và đẳng cấp | Pop Type / Social Class | 72 | 6 | 8.33% | 1 | 6 / 0 | 2 / 4 / 0 | 4 |
| Dân cư và đẳng cấp | Estate | 1.093 | 17 | 1.56% | 2 | 17 / 0 | 4 / 13 / 0 | 13 |
| Dân cư và đẳng cấp | Nobility | 1.272 | 11 | 0.86% | 2 | 2 / 9 | 1 / 10 / 0 | 10 |
| Dân cư và đẳng cấp | Noble | 780 | 15 | 1.92% | 2 | 4 / 11 | 3 / 12 / 0 | 12 |
| Dân cư và đẳng cấp | Clergy | 793 | 12 | 1.51% | 2 | 1 / 11 | 1 / 11 / 0 | 11 |
| Dân cư và đẳng cấp | Cleric | 108 | 9 | 8.33% | 2 | 1 / 8 | 1 / 8 / 0 | 8 |
| Dân cư và đẳng cấp | Burghers | 661 | 14 | 2.12% | 1 | 14 / 0 | 4 / 10 / 0 | 10 |
| Dân cư và đẳng cấp | Commoners | 438 | 32 | 7.31% | 2 | 2 / 30 | 2 / 23 / 7 | 30 |
| Dân cư và đẳng cấp | Peasants | 451 | 22 | 4.88% | 2 | 3 / 19 | 3 / 19 / 0 | 19 |
| Quân sự | Levy | 715 | 17 | 2.38% | 2 | 17 / 0 | 5 / 12 / 0 | 12 |
| Quân sự | Regiment | 397 | 12 | 3.02% | 1 | 12 / 0 | 2 / 10 / 0 | 10 |
| Quân sự | Standing Army | 57 | 10 | 17.54% | 1 | 10 / 0 | 2 / 8 / 0 | 8 |
| Quân sự | Regular Army | 17 | 11 | 64.71% | 1 | 11 / 0 | 4 / 7 / 0 | 7 |
| Chỉ số và quan hệ | Stability | 435 | 14 | 3.22% | 2 | 6 / 8 | 2 / 12 / 0 | 12 |
| Chỉ số và quan hệ | Legitimacy | 241 | 15 | 6.22% | 2 | 9 / 6 | 3 / 12 / 0 | 12 |
| Chỉ số và quan hệ | Prestige | 420 | 16 | 3.81% | 2 | 6 / 10 | 2 / 14 / 0 | 14 |
| Chỉ số và quan hệ | Opinion | 620 | 25 | 4.03% | 2 | 25 / 0 | 3 / 22 / 0 | 22 |
| Chỉ số và quan hệ | Trust | 413 | 14 | 3.39% | 2 | 5 / 9 | 3 / 11 / 0 | 11 |
| Quyền lực và quản trị | Authority | 1.258 | 24 | 1.91% | 3 | 3 / 21 | 3 / 21 / 0 | 21 |
| Quyền lực và quản trị | Power | 2.788 | 34 | 1.22% | 4 | 9 / 25 | 9 / 25 / 0 | 25 |
| Quyền lực và quản trị | Control | 1.467 | 30 | 2.04% | 3 | 9 / 21 | 4 / 21 / 5 | 26 |
| Quyền lực và quản trị | Proximity | 176 | 23 | 13.07% | 2 | 12 / 11 | 2 / 21 / 0 | 21 |
| Tôn giáo và kinh tế | Religion | 1.042 | 9 | 0.86% | 1 | 9 / 0 | 3 / 6 / 0 | 6 |
| Tôn giáo và kinh tế | Faith | 1.094 | 21 | 1.92% | 2 | 0 / 21 | 0 / 21 / 0 | 21 |
| Tôn giáo và kinh tế | Industry | 250 | 24 | 9.60% | 3 | 8 / 16 | 2 / 22 / 0 | 22 |
| **Tổng** | **46 thuật ngữ** | **40.439** | **741** | **1.83%** | **87** | **389 / 352** | **111 / 614 / 16** | **630** |

## 3. Phân bố theo lĩnh vực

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

### 4.3. Thuật ngữ có nhiều ngữ cảnh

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

- `GLOSSARY_CONCORDANCE.csv`: **36.146.410** bytes = **36.15 MB** (34.47 MiB), 40.439 dòng dữ liệu (entry × thuật ngữ), UTF-8, xuống dòng LF; SHA-256 `7454575ac7f5227f950ce287a11211949927bb1c216589278f1f388c07c8771f`.
- Nén gzip tái lập (`gzip.compress(..., mtime=0, compresslevel=9)` trong môi trường hiện tại): **8.195.423** bytes (~8.20 MB), tỷ lệ **22.7%** so với CSV; SHA-256 `14b31e252b883a5bc8da3e9f468d07515d0a6c0aa0cc2bcca1a2018f64890f18`. Lưu ý: nội dung nén có thể khác giữa các phiên bản zlib; bản CSV UTF-8/LF là nguồn chuẩn, còn gzip chỉ là dạng phân phối.
- Tái lập: chạy lại `build_concordance.py` từ commit nguồn cố định + `senses.tsv` + `annotations.tsv` cho ra cùng CSV (SHA-256 ở trên). Ảnh hưởng kích thước repo: CSV là tệp lớn nhất trong PR #6; các TSV/script/manifest chỉ chiếm vài trăm KB.

### 6.2. Đánh giá 4 phương án

| Phương án | Cách làm | Lợi ích | Rủi ro / chi phí | Đánh giá hiện tại |
|---|---|---|---|---|
| **A. Giữ CSV trong Git (nguyên trạng PR #6)** | Track `GLOSSARY_CONCORDANCE.csv` (36.15 MB) trực tiếp | Truy cập tức thì sau clone; không cần build; `verify.py` kiểm tra trực tiếp; text diff được | Mỗi lần cập nhật thêm ~36 MB (pack có thể giảm nhưng vẫn lớn); diff/PR review cồng kềnh; repo phình theo lịch sử | **Giữ ở PR này** vì chưa có phương án thay thế được Project Owner chấp thuận; tuyệt đối không xóa trước khi bảo đảm tái lập/truy xuất |
| **B. Xuất CSV nén tái lập trong Git** | Track `GLOSSARY_CONCORDANCE.csv.gz` (~8.20 MB, ~23% kích thước CSV) + script sinh lại CSV | Giảm ~77% dung lượng Git; vẫn một artifact trong repo; hash kiểm tra được; giảm nguy cơ clone chậm | Blob nhị phân khó diff/review trong PR; gzip không đảm bảo byte-identical giữa các zlib; vẫn chiếm dung lượng lịch sử mỗi lần cập nhật | Phương án trung gian nếu bắt buộc lưu trong Git; không thay thế việc kiểm chứng tái lập |
| **C. Chỉ lưu script + TSV + manifest; sinh CSV khi cần** | Git giữ `build_concordance.py`, `render_docs.py`, `verify.py`, `senses.tsv`, `annotations.tsv`, `source_manifest.csv`, `stats.json`; CSV không track | Repo nhỏ nhất (TSV/script vài trăm KB); một nguồn sự thật cho phán định thủ công; CSV luôn dẫn xuất, tránh lệch; người dùng tự tái lập theo hash | Cần git truy cập commit nguồn cố định + Python; mỗi lần đọc phải build; người không kỹ thuật khó truy cập trực tiếp; cần tài liệu và môi trường tái lập; chưa chứng minh đủ với mọi môi trường | **Mục tiêu dài hạn (nguồn sự thật)** kết hợp D; chỉ chuyển sau khi kiểm chứng tái lập và có quyết định riêng |
| **D. Phân phối CSV như artifact riêng** | Đăng CSV (hoặc `.csv.gz` ~8.20 MB) làm release asset/artifact kèm manifest SHA-256, runtime/commit | Repo Git gọn; người dùng/CI tải trực tiếp không cần clone; có thể nén; tách vòng đời artifact khỏi PR | Cần hạ tầng/hosting và quyền truy cập (repo private); dễ trôi phiên bản nếu không khóa commit + hash; quản lý link/tồn kho; không tự động đồng bộ với Git | **Mục tiêu dài hạn (kênh phân phối)** kết hợp C; ghi rõ commit nguồn, phiên bản script và SHA-256 |

**Khuyến nghị:** (1) Trong PR #6 hiện tại, **giữ nguyên CSV trong Git (A)**, không xóa, không đổi sang `.gz`, không đổi quy trình phân phối. (2) Đề xuất Project Owner chấp thuận lộ trình **C + D**: TSV/script/manifest là nguồn sự thật trong Git, CSV được build tái lập; người dùng nhận artifact nén qua kênh riêng có manifest SHA-256 và commit nguồn. (3) Nếu muốn giảm dung lượng Git ngay mà vẫn giữ trong repo, cân nhắc **B** như bước trung gian. (4) Mọi thay đổi xóa/ngừng track CSV phải thực hiện trong thay đổi riêng, sau khi đã chứng minh tái lập byte-identical (hoặc chấp thuận khác biệt có kiểm soát), ghi nhận quyết định của Project Owner/ReviewDecision và không làm mất khả năng truy xuất; **không làm trong PR này**.

## 7. Rà soát độc lập lần hai theo cụm

Chưa thực hiện bất kỳ dòng nào (**0/741**); toàn bộ 741 dòng đã rà soát là phán định ban đầu của một người khảo sát. Quy trình, biểu mẫu, thứ tự ưu tiên và câu hỏi trọng tâm cho từng cụm nằm trong `GLOSSARY_REVIEW_RECOMMENDATIONS.md` (mục “Quy trình rà soát độc lập lần hai theo cụm”). Tóm tắt quy mô 7 cụm:

| Cụm rà soát | Dòng Tầng 1 | Đã rà soát | Bao phủ | Nghĩa | Tin cậy Cao/TB | Cần rà soát độc lập | Đã rà soát độc lập |
|---|---:|---:|---:|---:|---|---:|---:|
| Subject / Vassal / Tributary / Overlord | 2.403 | 70 | 2.91% | 10 | 55/15 | 58 | 0 |
| Country / State / Nation | 9.049 | 40 | 0.44% | 6 | 13/27 | 38 | 0 |
| Estate / Commoners / Peasants / Pop Type | 2.054 | 77 | 3.75% | 7 | 28/49 | 66 | 0 |
| Levy / Regiment / Standing Army | 1.169 | 39 | 3.34% | 4 | 39/0 | 30 | 0 |
| Control / Proximity | 1.643 | 53 | 3.23% | 5 | 21/32 | 47 | 0 |
| Opinion / Trust | 1.033 | 39 | 3.78% | 4 | 30/9 | 33 | 0 |
| Annexation / Integration | 699 | 38 | 5.44% | 5 | 16/22 | 33 | 0 |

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

- **Chưa rà soát độc lập:** 0/741 dòng; 630 dòng ưu tiên chưa có người thứ hai kiểm tra; chưa có thống kê đồng thuận giữa hai người.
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
