# EU5VH — Program Architecture

**Document ID:** EU5VH-PROGRAM-ARCHITECTURE  
**Version:** 1.0 — Correction 1  
**Status:** DRAFT — Pending Independent Architecture Conformance Review  
**Correction Scope:** R-01, R-02, R-03, R-04  
**Supersedes:** Program Architecture v1.0 Draft  
**Architecture Baseline:** DATA-001 v0.4; DATA-002 v0.8, subject to D-07 and D-10

---

## 1. Mục tiêu và nguyên tắc kiến trúc

Program Architecture xác định cấu trúc tổng thể, các tầng trách nhiệm, luồng dữ liệu, quy trình sản xuất bản dịch và các cổng kiểm định của EU5VH.

Mục tiêu là xây dựng một chương trình Việt hóa có khả năng:

1. Đồng bộ bản dịch với English Localization v1.4.10.
2. Bảo toàn cấu trúc và tính toàn vẹn kỹ thuật của dữ liệu localization.
3. Bảo đảm tính chính xác ngữ nghĩa, nhất quán thuật ngữ và phù hợp lịch sử.
4. Tổ chức quy trình dịch thuật có thể truy nguyên, kiểm tra và mở rộng.
5. Kiểm soát việc nghiệm thu và phát hành theo các điều kiện độc lập, minh bạch.

### 1.1. Các nguyên tắc nền tảng

- **Source of Truth:** English Localization v1.4.10 là nguồn chuẩn cho cấu trúc và nội dung nguồn.
- **Legacy Data:** Vietnamese Localization v1.2.4 là tài sản kế thừa, không mặc nhiên được coi là chính xác hoặc đồng bộ với nguồn hiện hành.
- **Separation of Concerns:** Data Completeness, Technical Integrity và Linguistic Quality là ba trụ cột kiểm soát chất lượng độc lập.
- **Traceability:** Mọi nội dung được xử lý phải có khả năng truy nguyên về nguồn, phiên bản, phạm vi và trạng thái.
- **Controlled Approval:** Không tự động chuyển Draft hoặc Pending thành Approved.
- **Evidence-Based Decisions:** Quyết định về dữ liệu và thuật ngữ phải dựa trên bằng chứng có thể kiểm tra.
- **Incremental Implementation:** Chỉ triển khai những thành phần cần thiết cho giai đoạn hiện tại; không mặc nhiên xây dựng hạ tầng hoặc hệ thống tự động hóa vượt phạm vi.

---

## 2. Kiến trúc tổng thể

EU5VH được tổ chức thành sáu tầng logic:

| Tầng | Thành phần | Trách nhiệm |
|---|---|---|
| L0 | Program Governance | Quản trị, quyết định, Commission và nghiệm thu |
| L1 | Source & Data Foundation | Quản lý nguồn, phiên bản và cấu trúc dữ liệu |
| L2 | Linguistic Foundation | Quản lý Glossary, Lexeme, Sense, TermRevision và ContextRule |
| L3 | Translation Production | Tiếp nhận, phân tích, dịch và hoàn thiện batch |
| L4 | Quality Assurance | Data Completeness, Technical Integrity và Linguistic Quality |
| L5 | Release Management | Kiểm soát tập dữ liệu đủ điều kiện phát hành |

### 2.1. Ba trụ cột chất lượng

**A. Data Completeness**

Đánh giá mức độ đầy đủ và tương ứng giữa dữ liệu nguồn và dữ liệu đích.

Bao gồm:

- Đối chiếu tệp.
- Đối chiếu key.
- Phân loại key thiếu, key thừa, key thay đổi và ứng viên đổi tên.
- Xác định phạm vi dữ liệu đủ điều kiện xử lý.

**B. Technical Integrity**

Đánh giá khả năng bảo toàn cấu trúc và tính hợp lệ kỹ thuật.

Bao gồm:

- Cú pháp `.yml`.
- Key và version.
- Variables và scopes.
- Formatting tags.
- Icons.
- Escape sequences.
- Encoding.
- Các kiểm tra hồi quy liên quan.

**C. Linguistic Quality**

Đánh giá chất lượng ngôn ngữ và ngữ nghĩa.

Bao gồm:

- Độ chính xác ngữ nghĩa.
- Độ phù hợp với cơ chế game.
- Tính nhất quán thuật ngữ.
- Tính tự nhiên của tiếng Việt.
- Văn phong lịch sử.
- Mức độ phù hợp với UI, tooltip, sự kiện và nội dung lịch sử.

Ba trụ cột được đánh giá độc lập. Kết quả đạt của một trụ cột không thay thế kết quả của hai trụ cột còn lại.

Translation Production là quy trình xuyên suốt sử dụng ba trụ cột này, không phải trụ cột chất lượng thứ tư.

---

## 3. Source & Data Foundation

### 3.1. Nguồn chuẩn

| Thành phần | Vai trò | Trạng thái |
|---|---|---|
| English Localization v1.4.10 | Nguồn chuẩn | Source of Truth |
| Vietnamese Localization v1.2.4 | Dữ liệu kế thừa | Legacy Data |
| Reconciled Target Dataset | Tập dữ liệu đích đã đối chiếu | Chưa hình thành đầy đủ |

### 3.2. Data Reconciliation

Data Reconciliation xác định mối quan hệ giữa dữ liệu nguồn và dữ liệu đích ở cấp tệp và cấp key.

Các hoạt động chính:

1. File Inventory.
2. File Correspondence.
3. Key Inventory.
4. Key Correspondence.
5. Source Revision Identification.
6. Missing and Extra Key Classification.
7. Renamed or Replaced Key Investigation.
8. Reconciliation Evidence.
9. Target Dataset Preparation.

Không được mặc nhiên xem một key có tên giống nhau là cùng một khái niệm nếu nội dung nguồn hoặc ngữ cảnh đã thay đổi.

Tương tự, không được tự động xem hai key khác tên là hai khái niệm khác nhau nếu có bằng chứng cho thấy chúng là trường hợp đổi tên hoặc thay thế.

### 3.3. Điều kiện sử dụng dữ liệu

Một tập dữ liệu chỉ được xem là đủ điều kiện cho một phạm vi xử lý khi:

- Nguồn và phiên bản nguồn đã được xác định.
- Phạm vi tệp và key đã được ghi nhận.
- Những khác biệt ảnh hưởng đến phạm vi đã được phân loại.
- Các trường hợp chưa xác định được quan hệ đã được ghi nhận.
- Không có giả định âm thầm về tính tương đương giữa dữ liệu cũ và dữ liệu mới.

---

## 4. Linguistic Foundation

### 4.1. Terminology Model

EU5VH sử dụng DATA-002 v0.8 làm mô hình ngữ nghĩa và quản trị thuật ngữ theo trạng thái chấp thuận hiện hành.

Các entity logic chính thức:

| Entity | Vai trò |
|---|---|
| Lexeme | Đơn vị từ vựng |
| Sense | Nghĩa cụ thể của Lexeme trong một phạm vi ngữ nghĩa |
| TermRevision | Phiên bản thuật ngữ độc lập, bất biến |
| ContextRule | Quy tắc xác định và sử dụng thuật ngữ theo ngữ cảnh |
| Sense Recognition Rule | Quy tắc nhận diện Sense |
| Term Usage Rule | Quy tắc sử dụng thuật ngữ |

Việc triển khai không bắt buộc phải có bảng vật lý hoặc database tương ứng.

### 4.2. Trạng thái thuật ngữ

| Trạng thái | Ý nghĩa |
|---|---|
| Draft | Đang đề xuất hoặc biên soạn |
| Pending | Chờ đánh giá hoặc quyết định |
| Approved | Được người có thẩm quyền phê duyệt |
| Deprecated | Không còn khuyến nghị sử dụng, nhưng vẫn giữ lịch sử |

Không tự động nâng cấp trạng thái thuật ngữ.

Các trường hợp Critical phải tuân thủ yêu cầu Independent Review theo DATA-002.

---

## 5. Translation Production

### 5.1. Quy trình sản xuất

Quy trình chuẩn:

1. Source Intake.
2. Context Analysis.
3. Terminology Analysis.
4. Translation Draft.
5. Linguistic Review.
6. Translation Approval.
7. Technical Validation.
8. Batch Acceptance.

Mỗi bước phải có đầu ra có thể kiểm tra và truy nguyên.

### 5.2. Phân biệt Translation Approval và Technical Validation

**Translation Approval** xác nhận chất lượng ngôn ngữ, ngữ nghĩa và thuật ngữ.

**Technical Validation** xác nhận tính toàn vẹn và hợp lệ kỹ thuật.

Hai hoạt động này độc lập về trách nhiệm và kết quả.

Một bản dịch vượt qua Technical Validation không mặc nhiên được Approved về ngôn ngữ. Ngược lại, một bản dịch được phê duyệt ngôn ngữ không mặc nhiên đủ điều kiện tích hợp nếu chưa vượt qua Technical Validation.

---

## 6. Pilot và Controlled Translation Production

### 6.1. Nguyên tắc phân biệt

Pilot Translation Batch và Controlled Translation Production là hai phạm vi triển khai khác nhau.

Pilot nhằm kiểm nghiệm quy trình và thu thập bằng chứng vận hành. Controlled Translation Production nhằm mở rộng sản xuất trên cơ sở quy trình đã được kiểm nghiệm và phạm vi dữ liệu được kiểm soát.

Không được đồng nhất hai phạm vi này hoặc áp đặt cùng một mức độ điều kiện đầu vào cho cả hai.

### 6.2. Pilot Translation Batch

Pilot được phép triển khai theo D-10 và phạm vi Implementation Scope đã được chấp thuận, nhưng từng Pilot Translation Batch cụ thể vẫn phải có Commission xác định phạm vi.

Pilot có thể bắt đầu trước khi hoàn tất toàn bộ Data Reconciliation, với điều kiện:

1. Phạm vi Pilot được xác định rõ theo tệp, key hoặc nhóm nội dung.
2. Nguồn tiếng Anh và phiên bản nguồn được xác định.
3. Dữ liệu đưa vào Pilot có đủ bằng chứng để xử lý trong phạm vi đã chọn.
4. Những khác biệt chưa được đối chiếu hoặc chưa xác định được quan hệ không bị coi là đã giải quyết.
5. Không sử dụng kết quả Pilot để tuyên bố toàn bộ dữ liệu dự án đã đầy đủ.
6. Technical Validation và Translation Approval được thực hiện độc lập.
7. Các vấn đề phát sinh được ghi nhận để đánh giá quy trình và kiến trúc.

Pilot không được sử dụng để hợp thức hóa dữ liệu nguồn chưa xác minh hoặc mở rộng phạm vi ngoài Commission.

### 6.3. Controlled Translation Production

Controlled Translation Production là hoạt động mở rộng sản xuất sau Pilot.

Trước khi một phạm vi dữ liệu được đưa vào Controlled Production, phải:

1. Xác định nguồn và phiên bản nguồn.
2. Hoàn thành Data Reconciliation đối với phạm vi dự kiến xử lý.
3. Phân loại và xử lý các khác biệt ảnh hưởng đến phạm vi.
4. Ghi nhận các key hoặc nội dung chưa xác định được quan hệ.
5. Xác định trạng thái dữ liệu đích.
6. Có quy trình Translation Production và QA đủ điều kiện sử dụng.
7. Có phạm vi batch và tiêu chí nghiệm thu rõ ràng.

Không bắt buộc phải hoàn tất Data Reconciliation cho toàn bộ repository trước khi bắt đầu bất kỳ Pilot nào.

Tuy nhiên, việc mở rộng Controlled Production không được dựa trên những vùng dữ liệu chưa có trạng thái đối chiếu đủ rõ ràng.

### 6.4. Quan hệ giữa hai giai đoạn

| Tiêu chí | Pilot Translation Batch | Controlled Translation Production |
|---|---|---|
| Mục tiêu | Kiểm nghiệm quy trình | Sản xuất có kiểm soát |
| Phạm vi | Nhỏ, xác định theo Commission | Mở rộng theo batch |
| Data Reconciliation | Bắt buộc trong phạm vi Pilot | Bắt buộc đối với phạm vi đưa vào sản xuất |
| Known Issues | Được phép tồn tại nếu đã ghi nhận và không làm mất tính hợp lệ của phạm vi | Phải được phân loại và kiểm soát trước khi mở rộng |
| Translation Approval | Bắt buộc | Bắt buộc |
| Technical Validation | Bắt buộc | Bắt buộc |
| Kết quả | Bằng chứng vận hành và Pilot Batch | Các batch sản xuất có thể truy nguyên và nghiệm thu |

Pilot không tự động cấp phép cho Controlled Production. Việc chuyển giai đoạn phải dựa trên kết quả đánh giá Pilot và quyết định có thẩm quyền.

---

## 7. Known Architecture Limitations và Architecture Feedback

### 7.1. Nguyên tắc quản lý

DATA-002 v0.8 đang được sử dụng theo trạng thái chấp thuận có điều kiện tại D-07.

Các Known Architecture Limitations đã xác định phải tiếp tục được ghi nhận và theo dõi. Không được coi các biện pháp kiểm soát vận hành tạm thời là bằng chứng rằng hạn chế kiến trúc đã được khắc phục.

### 7.2. Architecture Feedback Register

Mỗi vấn đề cần được ghi nhận tối thiểu với các thông tin:

| Trường | Nội dung |
|---|---|
| Feedback ID | Mã định danh |
| Source | Tài liệu, quy trình hoặc tình huống phát sinh |
| Related Limitation | Known Architecture Limitation liên quan, nếu có |
| Description | Mô tả vấn đề |
| Evidence | Bằng chứng quan sát được |
| Impact | Ảnh hưởng đến quy trình hoặc dữ liệu |
| Proposed Action | Đề xuất xử lý |
| Status | Draft / Pending / Approved / Resolved |
| Decision Reference | Quyết định liên quan, nếu có |

Register này là phương tiện ghi nhận và theo dõi, không phải một hệ thống quản lý tự động hoặc một cơ chế tự động sửa kiến trúc.

### 7.3. Kiểm soát trong khi triển khai

Trong thời gian DATA-002 v0.8 còn các Known Architecture Limitations:

- Không suy diễn tính vắng mặt, SAT/UNSAT hoặc tính tối ưu nếu chưa đủ bằng chứng và miền ngữ cảnh.
- Duy trì khả năng truy nguyên nguồn và phiên bản.
- Ghi nhận rõ phiên bản thuật ngữ, đối tượng được xác nhận và quyết định liên quan.
- Không giả định lifecycle engine đã hoàn chỉnh.
- Công khai xung đột lợi ích và điều kiện đánh giá.
- Không tự động tổng hợp Risk hoặc lan truyền quyết định phụ thuộc khi chưa có quy tắc đầy đủ.

Các biện pháp trên là kiểm soát vận hành tạm thời, không thay thế Correction Pass đối với DATA-002.

### 7.4. Architecture Correction Workflow

Khi có bằng chứng cho thấy một hạn chế kiến trúc ảnh hưởng đến khả năng vận hành:

1. Ghi nhận vấn đề vào Architecture Feedback Register.
2. Xác định bằng chứng và phạm vi ảnh hưởng.
3. Đánh giá mức độ ảnh hưởng đến DATA-001, DATA-002 hoặc Program Architecture.
4. Đề xuất Correction Pass có phạm vi cụ thể.
5. Thực hiện Correction Pass sau khi được chấp thuận.
6. Tiến hành Independent Architecture Conformance Review.
7. Trình quyết định phê duyệt phiên bản sửa đổi.

Không được âm thầm thay đổi mô hình dữ liệu hoặc quy tắc kiến trúc thông qua các quy ước vận hành riêng.

---

## 8. Quality Assurance

### 8.1. Data Completeness QA

Đánh giá:

- Tính đầy đủ của file inventory.
- Tính đầy đủ của key inventory.
- Mức độ đối chiếu source-target.
- Missing keys và extra keys.
- Renamed/replaced candidates.
- Các trường hợp chưa xác định được quan hệ.

### 8.2. Technical Integrity QA

Đánh giá:

- Cú pháp và cấu trúc `.yml`.
- Key và version.
- Variables và scopes.
- Formatting tags.
- Icons.
- Escape sequences.
- Encoding.
- Các điều kiện hồi quy theo Technical Integrity Test Corpus.

Technical QA gồm hai cấp:

**Static Validation:** Kiểm tra bằng scripts, parser và test corpus.

**Runtime Validation:** Kiểm tra trong môi trường game thực tế.

Static Validation PASS không đồng nghĩa với Runtime Validation PASS.

### 8.3. Linguistic Quality QA

Đánh giá:

- Semantic Accuracy.
- Contextual Accuracy.
- Terminology Consistency.
- Vietnamese Naturalness.
- Historical Register.
- UI and Tooltip Suitability.

Các trường hợp có rủi ro ngữ nghĩa hoặc thuật ngữ Critical phải được chuyển đến Independent Review theo quy định hiện hành.

---

## 9. Acceptance Gates

### 9.1. Nguyên tắc

Các kết quả kiểm định phải được ghi nhận riêng biệt.

Không sử dụng một trạng thái PASS tổng hợp để che khuất một trụ cột chưa đạt hoặc một điều kiện chưa được kiểm tra.

### 9.2. Các cổng nghiệm thu

| Gate | Nội dung | Kết quả cần ghi nhận |
|---|---|---|
| G-DC | Data Completeness | PASS / PASS WITH LIMITATIONS / FAIL / NOT ASSESSED |
| G-LA | Translation Approval | APPROVED / PENDING / REJECTED / NOT ASSESSED |
| G-TI | Technical Validation | PASS / PASS WITH LIMITATIONS / FAIL / NOT ASSESSED |
| G-KL | Known Limitations & Outstanding Issues | ACCEPTED / PENDING / BLOCKING / NOT ASSESSED |
| G-RA | Release Acceptance | ACCEPTED / PENDING / REJECTED / NOT ASSESSED |

### 9.3. Quy tắc diễn giải

**Data Completeness**

- PASS: Phạm vi dữ liệu đã được đối chiếu đầy đủ theo tiêu chí áp dụng.
- PASS WITH LIMITATIONS: Còn khác biệt hoặc trường hợp chưa xác định, nhưng đã được ghi nhận và không làm mất tính hợp lệ của phạm vi được nghiệm thu.
- FAIL: Có thiếu sót hoặc sai lệch ảnh hưởng trực tiếp đến tính hợp lệ của phạm vi.
- NOT ASSESSED: Chưa có đủ hoạt động kiểm tra.

**Translation Approval**

- APPROVED: Nội dung đã được phê duyệt về ngôn ngữ và ngữ nghĩa.
- PENDING: Đang chờ review hoặc quyết định.
- REJECTED: Không đạt yêu cầu phê duyệt.
- NOT ASSESSED: Chưa được đánh giá.

**Technical Validation**

- PASS: Đạt toàn bộ tiêu chí kỹ thuật áp dụng.
- PASS WITH LIMITATIONS: Có giới hạn được ghi nhận, không vi phạm điều kiện bắt buộc của phạm vi.
- FAIL: Có lỗi kỹ thuật không được chấp nhận.
- NOT ASSESSED: Chưa thực hiện kiểm tra.

**Known Limitations & Outstanding Issues**

- ACCEPTED: Các vấn đề còn tồn tại đã được ghi nhận, đánh giá và chấp nhận trong phạm vi cụ thể.
- PENDING: Chưa có quyết định xử lý hoặc chấp nhận.
- BLOCKING: Có vấn đề ngăn cản nghiệm thu hoặc phát hành.
- NOT ASSESSED: Chưa đánh giá.

Việc chấp nhận một Known Limitation không đồng nghĩa với việc hạn chế đó đã được khắc phục.

### 9.4. Release Acceptance

Một batch chỉ đủ điều kiện phát hành khi:

1. G-DC đạt mức chấp nhận phù hợp với phạm vi.
2. G-LA có trạng thái APPROVED.
3. G-TI đạt PASS hoặc PASS WITH LIMITATIONS trong giới hạn được chấp nhận.
4. G-KL không còn vấn đề BLOCKING.
5. Các vấn đề PENDING đã được đánh giá và không ngăn cản phạm vi phát hành.
6. Có manifest xác định chính xác các tệp và phiên bản được phát hành.

Không được phát hành nội dung đang PENDING Translation Approval.

Không được tuyên bố Runtime Validation PASS nếu chưa kiểm thử trong game thực tế.

### 9.5. Báo cáo nghiệm thu

Mỗi batch phải có báo cáo ghi nhận riêng:

| Hạng mục | Trạng thái | Bằng chứng / Reference |
|---|---|---|
| Data Completeness | | |
| Translation Approval | | |
| Technical Validation | | |
| Known Limitations | | |
| Outstanding Issues | | |
| Release Acceptance | | |

Trạng thái tổng thể của batch phải phản ánh điều kiện hạn chế nhất trong các điều kiện bắt buộc, không được lấy trung bình hoặc gộp các kết quả độc lập.

---

## 10. Release Management

### 10.1. Release Candidate

Release Candidate là tập hợp các tệp đã vượt qua các điều kiện nghiệm thu áp dụng và được xác định rõ trong manifest.

Manifest cần ghi nhận tối thiểu:

- Tên tệp.
- Source version.
- Source revision hoặc commit reference.
- Target revision hoặc commit reference.
- Batch ID.
- Translation Approval status.
- Technical Validation status.
- Data Completeness status.
- Outstanding Issues.
- Release eligibility.

### 10.2. Release Approval

Release Approval thuộc thẩm quyền Project Owner.

Không tự động phát hành chỉ vì batch đã hoàn thành dịch thuật hoặc kiểm tra kỹ thuật.

Việc tích hợp vào nhánh phát hành và công bố bản Việt hóa phải tuân thủ quy trình repository và quyết định phát hành tương ứng.

---

## 11. Các loại Lifecycle

### 11.1. Nguyên tắc phân biệt

Lifecycle trong EU5VH không phải một chuỗi trạng thái chung áp dụng cho mọi đối tượng.

Các đối tượng quản trị khác nhau có mục đích, điều kiện chuyển trạng thái và thẩm quyền quyết định khác nhau. Vì vậy, Program Architecture phân biệt bốn loại lifecycle độc lập.

Các lifecycle này được ghi nhận bằng tài liệu, decision records và trạng thái công việc hiện có. Việc phân biệt chúng không đồng nghĩa với việc triển khai lifecycle engine.

### 11.2. Decision Lifecycle

Decision Lifecycle quản lý vòng đời của quyết định quản trị.

Các trạng thái và bước xử lý:

1. Proposed.
2. Pending Review.
3. Approved / Rejected.
4. Superseded hoặc Revoked khi có quyết định thay thế hoặc thu hồi hợp lệ.

Một quyết định chỉ có hiệu lực khi được người có thẩm quyền phê duyệt.

Quyết định đã được phê duyệt phải giữ được lịch sử và tham chiếu đến quyết định thay thế nếu có.

### 11.3. Document Lifecycle

Document Lifecycle quản lý vòng đời tài liệu kiến trúc, đặc tả và quy trình.

Các trạng thái:

- Draft.
- Pending Review.
- Approved.
- Superseded.
- Deprecated.

Quy tắc:

- Draft không phải tài liệu chuẩn.
- Pending không được sử dụng như quyết định đã phê duyệt.
- Approved là phiên bản được công nhận trong phạm vi quyết định phê duyệt.
- Superseded chỉ rõ tài liệu thay thế.
- Deprecated giữ lại để truy nguyên lịch sử, không còn được khuyến nghị sử dụng.

### 11.4. Work / Commission Lifecycle

Work / Commission Lifecycle quản lý công việc được giao và phạm vi được ủy quyền.

Các trạng thái vận hành:

1. Proposed.
2. Pending Owner Approval.
3. Commissioned.
4. In Progress.
5. Completed — Pending Review.
6. Accepted / Rejected / Accepted with Limitations.
7. Closed.

Một công việc chỉ được coi là Commissioned sau khi có sự chấp thuận của Project Owner.

Completed không đồng nghĩa với Accepted.

Việc hoàn thành công việc không tự động cho phép merge, release hoặc thay đổi tài liệu Approved ngoài phạm vi được ủy quyền.

### 11.5. Translation and Release Lifecycle

Translation and Release Lifecycle quản lý nội dung bản dịch từ lúc tiếp nhận đến khi phát hành.

Các bước:

1. Source Intake.
2. Reconciliation / Scope Confirmation.
3. Translation Draft.
4. Linguistic Review.
5. Translation Approval.
6. Technical Validation.
7. Batch Acceptance.
8. Release Candidate.
9. Release Approval.
10. Released.

Một bản dịch có thể hoàn tất một bước nhưng vẫn Pending ở bước khác.

Translation Approval và Technical Validation là hai kết quả độc lập, không được gộp thành một trạng thái duy nhất.

### 11.6. Giới hạn triển khai

Việc phân biệt bốn lifecycle chỉ nhằm chuẩn hóa cách hiểu và ghi nhận trạng thái trong giai đoạn hiện tại.

Không thuộc phạm vi của Program Architecture v1.0 Correction 1:

- Xây dựng lifecycle engine.
- Xây dựng state machine tự động.
- Xây dựng workflow service.
- Tự động chuyển trạng thái.
- Tự động lan truyền quyết định giữa các lifecycle.

---

## 12. Các giai đoạn triển khai

### Phase 0 — Foundation

- DATA-001.
- DATA-002.
- Technical Integrity Foundation.
- Test Corpus.
- Program Architecture.

### Phase 1 — Repository Audit

- Kiểm kê cấu trúc repository.
- Đối chiếu tệp và key.
- Phân loại sai khác.
- Xác định các trường hợp cần điều tra.
- Independent Audit Review.

### Phase 2 — Data Reconciliation

- Xác lập quan hệ source-target.
- Phân loại missing, extra, renamed và replaced keys.
- Chuẩn bị tập dữ liệu đích.
- Nghiệm thu phạm vi dữ liệu.

### Phase 3 — Translation Production

- Commission Pilot Translation Batch.
- Đánh giá Pilot.
- Mở rộng Controlled Translation Production khi đủ điều kiện.
- Quản lý thuật ngữ và review.

### Phase 4 — Quality Assurance

- Data Completeness QA.
- Technical Integrity QA.
- Linguistic Quality QA.
- Independent Review khi cần thiết.

### Phase 5 — Release

- Chuẩn bị Release Candidate.
- Nghiệm thu các Acceptance Gates.
- Release Approval.
- Phát hành.

Các phase là định hướng tổ chức công việc, không phải điều kiện tuần tự tuyệt đối cho mọi hoạt động. Riêng Pilot có thể được thực hiện trên phạm vi dữ liệu đã xác định và đủ điều kiện, ngay cả khi Repository Audit hoặc Data Reconciliation toàn dự án chưa hoàn tất.

---

## 13. Phân quyền và trách nhiệm

| Chủ thể | Trách nhiệm |
|---|---|
| Project Owner | Phê duyệt kiến trúc, Commission, quyết định quan trọng, nghiệm thu và phát hành |
| ChatGPT | Phân tích kiến trúc, ngữ nghĩa, thuật ngữ, đề xuất bản dịch và Independent Review |
| Copilot Coding Agent | Thực hiện công việc repository và kỹ thuật theo Commission |
| Automated Test Suite | Thực hiện các kiểm tra tự động theo phạm vi và tiêu chí đã phê duyệt |
| Independent Reviewer | Đánh giá độc lập các kết quả, tài liệu hoặc quyết định được giao review |

Không chủ thể nào được tự ý mở rộng phạm vi Commission.

Copilot không mặc nhiên có quyền sửa tài liệu Approved, sửa localization ngoài phạm vi, merge PR hoặc phát hành.

---

## 14. Phạm vi không thuộc Correction 1

Correction 1 chỉ xử lý bốn vấn đề R-01 đến R-04:

- R-01 — Pilot vs Controlled Production.
- R-02 — Known Architecture Limitations.
- R-03 — Lifecycle Separation.
- R-04 — Acceptance Gates.

Không mở rộng Correction 1 sang:

- Thay đổi DATA-001 hoặc DATA-002.
- Thiết kế database, API hoặc service.
- Xây dựng lifecycle engine.
- Xây dựng hệ thống tự động phê duyệt ngữ nghĩa.
- Thay đổi mô hình Lexeme / Sense / TermRevision / ContextRule.
- Thay đổi cấu trúc repository.
- Bắt đầu hoặc mở rộng Translation Pilot.
- Sửa đổi localization files.
- Thay đổi các quyết định kiến trúc khác ngoài bốn hạng mục được xác định.

Các vấn đề ngoài phạm vi, nếu phát hiện, phải được ghi nhận riêng và không tự động đưa vào Correction 1.

---

## 15. Correction Record

| ID | Vấn đề | Nội dung hiệu chỉnh | Trạng thái |
|---|---|---|---|
| R-01 | Pilot vs Controlled Production | Tách điều kiện Pilot và Controlled Production; cho phép Pilot giới hạn trước khi hoàn tất toàn bộ Reconciliation | Corrected |
| R-02 | Known Architecture Limitations | Bổ sung Architecture Feedback Register và Correction Workflow; phân biệt workaround với kiến trúc đã khắc phục | Corrected |
| R-03 | Lifecycle | Tách Decision, Document, Work/Commission và Translation/Release Lifecycle | Corrected |
| R-04 | Acceptance Gates | Tách các cổng Data Completeness, Translation Approval, Technical Validation, Known Limitations và Release Acceptance | Corrected |

### 15.1. Correction Completion Criteria

Correction Pass 1 được xem là hoàn tất về mặt biên soạn khi:

1. Bốn vấn đề R-01 đến R-04 đã được xử lý trong tài liệu.
2. Không có thay đổi ngoài phạm vi Correction.
3. Các quy tắc mới không mâu thuẫn với D-07 và D-10.
4. Các điều kiện nghiệm thu có thể được diễn giải và kiểm tra độc lập.
5. Các giới hạn triển khai được nêu rõ.

### 15.2. Review Status

**DRAFT — Pending Independent Architecture Conformance Review**

Correction Pass 1 đã hoàn tất về mặt biên soạn. Điều này không đồng nghĩa với việc tài liệu đã được Independent Review, Approved hoặc có hiệu lực thay thế phiên bản kiến trúc trước đó.

Việc phê duyệt chính thức thuộc thẩm quyền Project Owner sau khi có kết quả Independent Architecture Conformance Review.

---

**End of Document**
