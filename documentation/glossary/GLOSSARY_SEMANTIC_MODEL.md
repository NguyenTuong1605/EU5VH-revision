# EU5VH — Multi-sense Terminology Model & EU5VH-DATA-001 Concordance (DRAFT)

> **Trạng thái: DRAFT — NOT APPROVED.** Không thuật ngữ nào được phê duyệt bởi tài liệu này.
- Tài liệu tham chiếu: `EU5VH-DATA-001` v0.4 (DRAFT, PR #5) — **không sửa đổi** trong PR này.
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


#### State

| Sense | Concept | Term tiếng Việt (Draft) | Ghi chú ngữ cảnh / quan hệ |
|---|---|---|---|
| `polity` | Thực thể nhà nước / quốc gia nói chung | Nhà nước / Quốc gia | Văn xuôi; không có concept State riêng. Thường trỏ tới cùng thực thể mà cơ chế gọi là Country. |
| `apparatus` | Bộ máy quyền lực / chính quyền trung ương | Nhà nước | Đối lập với Giáo hội, đẳng cấp hoặc địa phương. |
| `condition` | Trạng thái, tình trạng | Tình trạng / Trạng thái | Nghĩa thông thường, KHÔNG phải thuật ngữ chính trị. |
| `compound` | Thành phần của từ ghép (city-state, state religion, imperial states) | Theo từ ghép (thành bang, quốc giáo...) | Không tách 'state' để dịch riêng. |

#### Subject

| Sense | Concept | Term tiếng Việt (Draft) | Ghi chú ngữ cảnh / quan hệ |
|---|---|---|---|
| `dependency` | Country lệ thuộc một Overlord; quy tắc tùy Subject Type | Quốc gia phụ thuộc | Khái niệm bao trùm Vassal, Tributary, March, Dominion, Fiefdom... |
| `people` | Thần dân của một người cai trị | Thần dân | Nghĩa khác hẳn khái niệm ngoại giao. |
| `topic` | Chủ đề, đối tượng được bàn tới | Chủ đề / Đề tài | Nghĩa thông thường. |
| `liable` | 'subject to': phải chịu, tùy thuộc | Phải chịu / Tùy thuộc | Cấu trúc ngữ pháp, không phải thuật ngữ. |

#### Integration

| Sense | Concept | Term tiếng Việt (Draft) | Ghi chú ngữ cảnh / quan hệ |
|---|---|---|---|
| `location_status` | Đưa Location bị chinh phục vào bộ máy quản lý (trạng thái Integrated) | Hợp nhất | Cấp Location; khác Annexation (cấp Country). Nằm trong thang colonized/conquered/integrated/core. |
| `annex_prose` | Văn xuôi dùng 'integration' để chỉ việc sáp nhập một thực thể | Sáp nhập | CHỒNG LẤN với Annexation: phải đọc ngữ cảnh. |
| `general` | Hòa nhập/kết hợp theo nghĩa thông thường | Hội nhập / Tích hợp / Kết hợp | Không phải trạng thái lãnh thổ. |

Tổng hợp toàn bộ 46 Lexeme: 87 sense đã nhận diện; 30/46 Lexeme có nhiều hơn một sense. Bảng đầy đủ các Lexeme đa nghĩa:

| Lexeme | Số nghĩa | Sense (số dòng Tầng 2) |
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

## 3. Hiện trạng Pass 2 và ánh xạ dữ liệu

Pass 2 hiện có: 46 thuật ngữ/Lexeme, 87 sense, 741 dòng đã rà soát ngữ nghĩa trên 40.439 dòng Tầng 1 (1.83%), 630 dòng cần rà soát độc lập theo tiêu chí ưu tiên, **0 dòng đã rà soát độc lập**, **0 thuật ngữ Approved**. Không có TermBinding/ReviewDecision độc lập nào được tạo.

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

**Không suy rộng thống kê:** 741/40.439 dòng Tầng 1 đã rà soát (1.83%) là mẫu chọn có chủ đích, không phải mẫu xác suất/đại diện; số sense là cận dưới; không dùng các tỷ lệ này để suy rộng độ chính xác hay phân bố nghĩa cho toàn bộ nguồn.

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

- Chưa rà soát độc lập dòng nào (0/741); toàn bộ 741 dòng là phán định ban đầu một người; 0 thuật ngữ Approved.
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
