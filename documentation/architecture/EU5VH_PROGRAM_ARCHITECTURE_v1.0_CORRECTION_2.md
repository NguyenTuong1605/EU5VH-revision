# EU5VH — Program Architecture
## Correction Pass 2

**Document ID:** EU5VH-PROGRAM-ARCHITECTURE  
**Version:** 1.0 — Correction 2  
**Status:** DRAFT — Correction Pass 2 Completed; Pending Independent Architecture Conformance Review  
**Correction Scope:** CR-01 to CR-06  
**Amends:** EU5VH_PROGRAM_ARCHITECTURE_v1.0_CORRECTION_1.md  
**Base Commit:** df1a021c2eef8d90f2ee3162b287e091f8b1d1b5

---

## 1. Mục đích và hiệu lực

Correction 2 xử lý đúng sáu vấn đề CR-01 đến CR-06 trong Independent Architecture Conformance Review đối với Correction 1. Các điều khoản dưới đây thay thế hoặc làm rõ các điều khoản tương ứng của Correction 1; nội dung không bị tác động tiếp tục được giữ nguyên.

Tài liệu vẫn là DRAFT cho đến khi có Independent Architecture Conformance Review và quyết định của Project Owner. Hoàn tất biên soạn không đồng nghĩa Approved hoặc có hiệu lực thay thế tài liệu trước đó.

Correction 2 không sửa localization files, DATA-001, DATA-002, Glossary, mô hình Lexeme/Sense/TermRevision/ContextRule; không xây dựng database, API, service, lifecycle engine; không tự cấp quyền Commission, merge hoặc release.

---

## 2. CR-01 — Tách biệt các Lifecycle và trạng thái

### 2.1. Nguyên tắc

Không tồn tại một lifecycle chung đại diện đồng thời cho bản dịch, kiểm định kỹ thuật, bằng chứng, điều kiện phát hành, ExportManifest và quyết định phát hành. Mỗi lifecycle/status quản lý một loại đối tượng riêng; trạng thái của đối tượng này không tự động chuyển trạng thái của đối tượng khác. Đây là mô hình quản trị và ghi nhận, không hàm ý triển khai workflow engine.

### 2.2. Translation Lifecycle

**Đối tượng:** nội dung dịch hoặc Translation Batch.

Trạng thái: SOURCE INTAKE → SCOPE CONFIRMED → TRANSLATION DRAFT → LINGUISTIC REVIEW → TRANSLATION APPROVED → BATCH ACCEPTED; có thể SUPERSEDED hoặc WITHDRAWN khi có căn cứ.

TRANSLATION APPROVED chỉ xác nhận chất lượng ngôn ngữ, ngữ nghĩa và thuật ngữ trong phạm vi được duyệt. Không chứng minh Technical Validation đã PASS hoặc nội dung đủ điều kiện phát hành.

### 2.3. Technical Validation Lifecycle

**Đối tượng:** một lần kiểm định kỹ thuật đối với target revision/batch cụ thể.

Trạng thái: NOT STARTED → IN PROGRESS → COMPLETED (PASS / PASS WITH LIMITATIONS / FAIL); kết quả có thể INVALIDATED khi target revision, source assumptions hoặc test basis thay đổi, hoặc SUPERSEDED bởi lần kiểm định mới.

Mỗi kết quả phải tham chiếu target revision, test corpus và phiên bản công cụ. Kết quả cũ không tự động áp dụng cho nội dung đã thay đổi. Static Validation PASS không đồng nghĩa Runtime Validation PASS.

### 2.4. Evidence Lifecycle / Evidence Status

**Đối tượng:** từng bằng chứng hoặc gói bằng chứng.

Trạng thái: NOT CREATED → DRAFT → SUBMITTED → VERIFIED; hoặc REJECTED, SUPERSEDED, INVALIDATED.

VERIFIED xác nhận bằng chứng đã được kiểm tra về nguồn gốc, phạm vi, tính toàn vẹn và sự phù hợp với tiêu chí. VERIFIED không đồng nghĩa claim được chứng minh đúng, gate được PASS, bản dịch được Approved hoặc batch được chấp nhận.

Mỗi evidence record phải ghi Evidence ID, claim/gate được hỗ trợ, source và revision, target revision/batch, phương pháp thu thập/kiểm tra, chủ thể tạo và xác minh, kết quả và giới hạn. Khi đầu vào làm thay đổi tính phù hợp, evidence phải được đánh giá lại.

### 2.5. Release Eligibility Status

**Đối tượng:** đánh giá điều kiện phát hành cho một ExportManifest revision cụ thể.

Giá trị: INELIGIBLE, PENDING, ELIGIBLE, ELIGIBLE WITH LIMITATIONS, WITHDRAWN.

ELIGIBLE chỉ xác nhận các điều kiện bắt buộc đã đạt tại thời điểm đánh giá; không phải Release Approval và không tự cấp quyền phát hành. Eligibility phải được đánh giá lại khi source revision, target revision, evidence, gate result hoặc manifest thay đổi. Không kế thừa kết quả tự động sang manifest mới.

### 2.6. ExportManifest Lifecycle

**Đối tượng:** một revision cụ thể của ExportManifest.

Trạng thái: DRAFT → FROZEN; sau đó có thể SUPERSEDED hoặc WITHDRAWN.

FROZEN có nghĩa manifest revision được đóng băng, không còn sửa tại chỗ; không có nghĩa đã ELIGIBLE, nghiệm thu hoặc được Project Owner Approved. Mọi thay đổi sau FROZEN phải tạo revision mới và đánh giá lại điều kiện phụ thuộc.

Manifest tối thiểu ghi Manifest ID/revision, danh sách file, source revision, target revision, batch, evidence references, gate results, outstanding issues, exception references và thời điểm freeze.

### 2.7. Release Approval Decision

**Đối tượng:** quyết định của Project Owner đối với một ExportManifest revision.

Trạng thái: PENDING, APPROVED, REJECTED, REVOKED hoặc SUPERSEDED. Quyết định phải tham chiếu đúng Manifest ID/revision và Release Eligibility snapshot. Khi manifest thay đổi, quyết định cũ không tự động cho phép phát hành revision mới.

### 2.8. Ranh giới ngữ nghĩa

| Đối tượng | Trả lời câu hỏi | Không chứng minh |
|---|---|---|
| Translation | Nội dung đã dịch/review/phê duyệt ngôn ngữ chưa? | Kỹ thuật đạt hoặc được phép phát hành |
| Technical Validation | Revision cụ thể đã vượt kiểm định kỹ thuật chưa? | Chất lượng ngôn ngữ hoặc release approval |
| Evidence | Bằng chứng đã được xác minh chưa? | Claim/gate đương nhiên PASS |
| Release Eligibility | Manifest có đủ điều kiện tại thời điểm đánh giá không? | Project Owner đã cho phép phát hành |
| ExportManifest | Artifact nào được đóng băng trong revision này? | Đủ điều kiện hoặc đã được duyệt phát hành |
| Release Approval | Project Owner đã cho phép phát hành manifest cụ thể chưa? | Manifest khác cũng được phép phát hành |

---

## 3. CR-02 — Tách Feedback Disposition và Correction Status

Architecture Feedback Register sử dụng trường **Feedback Disposition** với các giá trị OPEN, TRIAGED, ACCEPTED FOR ACTION, REJECTED, DEFERRED, CLOSED. Trường này chỉ biểu thị cách tổ chức phân loại/xử lý phản hồi, không biểu thị tiến độ Correction.

Mỗi Correction có mã định danh và trường **Correction Status** độc lập: NOT PROPOSED, PROPOSED, PENDING OWNER APPROVAL, COMMISSIONED, IN PROGRESS, IMPLEMENTED — PENDING VERIFICATION, VERIFIED, REJECTED hoặc CANCELLED.

IMPLEMENTED không đồng nghĩa VERIFIED. VERIFIED chỉ được sử dụng khi có bằng chứng kiểm tra phù hợp. Feedback CLOSED không tự động làm Correction VERIFIED; Correction VERIFIED không tự động đóng Feedback nếu tác động thực tế chưa được xác nhận. Một Feedback có thể dẫn đến nhiều Correction và một Correction có thể xử lý nhiều Feedback. Không dùng chung một trường Status.

---

## 4. CR-03 — Chính sách PASS WITH LIMITATIONS

### 4.1. Thẩm quyền và hồ sơ ngoại lệ

PASS WITH LIMITATIONS không phải cơ chế miễn trừ chung. Project Owner là chủ thể duy nhất có quyền chấp thuận ngoại lệ ở cấp chương trình/phát hành. Reviewer chỉ đánh giá, kiến nghị và ghi nhận bằng chứng.

Mỗi ngoại lệ phải ghi: Exception ID; gate/tiêu chí bị ảnh hưởng; mô tả và nguyên nhân; bằng chứng; phạm vi batch/file/key; source và target revision; ExportManifest ID/revision nếu liên quan; rủi ro còn lại và biện pháp giảm thiểu; người chịu trách nhiệm; thời hạn/điều kiện hết hiệu lực; quyết định và ngày quyết định của Project Owner.

Ngoại lệ chỉ có hiệu lực đối với phạm vi, revision và điều kiện được nêu. Không suy rộng sang batch, revision hoặc manifest khác.

### 4.2. Điều kiện không được miễn trừ

Không được dùng PASS WITH LIMITATIONS để bỏ qua lỗi cú pháp làm dữ liệu không thể phân tích/nạp; mất hoặc hỏng key/version bắt buộc; biến/scope/cấu trúc điều khiển bị biến đổi trái yêu cầu; formatting token, icon hoặc escape sequence bị hỏng khi là điều kiện bắt buộc; hoặc bất kỳ lỗi nào đã được xác định là blocker/bất biến kỹ thuật bắt buộc.

Danh sách này không trao quyền phân loại lại lỗi bắt buộc thành lỗi có thể miễn trừ.

### 4.3. Hiệu lực, tái đánh giá và PENDING

Khi source revision, target revision, manifest, test basis hoặc ngữ cảnh liên quan thay đổi, ngoại lệ không tự động được kế thừa; phải đánh giá lại và có quyết định mới nếu cần. Chấp thuận ngoại lệ không có nghĩa limitation đã được khắc phục.

PENDING là chưa có quyết định, không phải chấp thuận ngầm. ACCEPTED WITH LIMITATIONS chỉ tồn tại khi có quyết định ngoại lệ hợp lệ, gắn phạm vi, revision, bằng chứng và hiệu lực rõ ràng. Một mục PENDING chỉ có thể được phân loại non-blocking nếu có căn cứ rằng nó không phải điều kiện bắt buộc và không ảnh hưởng tính hợp lệ của phạm vi; việc đó không biến PENDING thành ACCEPTED. PENDING đối với điều kiện bắt buộc hoặc có tác động chưa rõ phải khiến Release Readiness là NOT READY.

---

## 5. CR-04 — Phân định G-RA và Release Approval

**G-RA — Release Readiness Assessment** là kết luận đánh giá mức độ sẵn sàng dựa trên bằng chứng và các gate liên quan. Kết quả: READY, READY WITH LIMITATIONS, NOT READY, NOT ASSESSED. READY WITH LIMITATIONS chỉ hợp lệ khi các ngoại lệ đã được Project Owner chấp thuận theo mục 4 và gắn đúng manifest/revision.

**R-AP — Project Owner Release Approval** là quyết định quản trị riêng của Project Owner. Kết quả: PENDING, APPROVED, REJECTED. R-AP phải tham chiếu đúng ExportManifest ID/revision, Release Eligibility snapshot và G-RA được xem xét.

Không được phát hành, tích hợp vào nhánh phát hành hoặc công bố bản Việt hóa nếu chưa có R-AP APPROVED đối với đúng ExportManifest revision. G-RA READY hoặc READY WITH LIMITATIONS không tự động phát sinh R-AP APPROVED. Manifest thay đổi sau quyết định thì phải đánh giá và xin quyết định cho revision mới.

---

## 6. CR-05 — Trạng thái và thẩm quyền DATA-001 v0.4

Trong repository tại thời điểm Correction 2 được biên soạn, DATA-001 v0.4 được ghi trạng thái DRAFT. Vì vậy, Program Architecture không được gọi DATA-001 v0.4 là Approved Architecture Baseline hoặc hàm ý rằng việc dẫn chiếu trong Program Architecture đã phê duyệt tài liệu đó.

DATA-001 v0.4 chỉ được ghi nhận là tài liệu tham chiếu DRAFT. Nội dung của nó không được viện dẫn như yêu cầu đã được phê duyệt nếu yêu cầu đó phụ thuộc vào một quyết định phê duyệt chưa có bằng chứng. Mọi phụ thuộc vào trạng thái Approved phải được đánh dấu Pending cho đến khi có Decision Record hợp lệ.

Việc thay đổi trạng thái DATA-001 thuộc quy trình phê duyệt riêng; Correction 2 không sửa đổi hoặc nâng cấp trạng thái DATA-001. DATA-002 v0.8 được chấp thuận có điều kiện theo D-07 và việc kích hoạt D-08 được ghi nhận theo D-10 không thể được suy diễn thành DATA-001 v0.4 đã Approved.

Nếu trạng thái DATA-001 thay đổi, Program Architecture phải cập nhật tham chiếu qua thay đổi tài liệu có kiểm soát và bằng chứng quyết định tương ứng.

---

## 7. CR-06 — QA là chiều kiểm soát xuyên suốt

### 7.1. Vị trí kiến trúc

Trong mô hình sáu tầng logic, L4 phải được hiểu là **Quality Control & Evidence** — năng lực kiểm soát xuyên suốt và quản lý bằng chứng. L4 không phải giai đoạn tuần tự chỉ bắt đầu sau Translation Production.

Data Completeness, Technical Integrity và Linguistic Quality là ba chiều kiểm soát độc lập, được áp dụng tại các điểm phù hợp trong toàn bộ vòng đời.

### 7.2. Điểm kiểm soát tối thiểu

| Giai đoạn | Data Completeness | Technical Integrity | Linguistic Quality |
|---|---|---|---|
| Source Intake | Xác định nguồn, phiên bản, file/key scope | Encoding, cấu trúc, khả năng đọc nguồn | Nhận diện loại nội dung và ngữ cảnh |
| Reconciliation / Scope | Đối chiếu file/key, phân loại sai khác | Kiểm tra cấu trúc và token cần bảo toàn | Phát hiện thay đổi ngữ cảnh ảnh hưởng nghĩa |
| Translation Draft | Theo dõi coverage trong scope | Kiểm tra key, biến, tag, icon, escape | Đánh giá ngữ nghĩa, thuật ngữ, văn phong |
| Linguistic Review | Xác nhận không bỏ sót mục trong scope | Kiểm tra chỉnh sửa ảnh hưởng cấu trúc | Review ngữ nghĩa, nhất quán, tự nhiên |
| Technical Validation | Kiểm tra target inventory/đối chiếu cần thiết | Static và Runtime Validation theo phạm vi | Ghi nhận lỗi ngôn ngữ phát hiện trong kiểm thử |
| Batch Acceptance | Xác nhận coverage và unresolved items | Xác nhận kết quả validation theo revision | Xác nhận Translation Approval |
| Release Readiness | Xác định completeness của manifest scope | Xác nhận bằng chứng kỹ thuật còn hiệu lực | Xác nhận nội dung đã được duyệt |

Các điểm trên là yêu cầu kiểm soát tối thiểu, không bắt buộc mọi ô phải có một phép kiểm tra độc lập nếu không phù hợp. Trường hợp không áp dụng phải ghi rõ phạm vi và lý do.

### 7.3. Production và QA

Translation Production tạo lập hoặc sửa đổi nội dung. QA đánh giá độc lập mức độ đáp ứng tiêu chí và ghi nhận bằng chứng. QA có thể phát hiện vấn đề ở bất kỳ giai đoạn nào; vấn đề được phản hồi về bước chịu trách nhiệm xử lý.

QA không chỉ là hậu kiểm và không thay thế Translation Approval, Technical Validation, Release Eligibility hoặc Release Approval.

---

## 8. Điều khoản thay thế và Correction Record

Đối với sáu vấn đề CR-01 đến CR-06, các điều khoản Correction 2 được ưu tiên so với nội dung không tương thích trong Correction 1 sau khi Correction 2 được phê duyệt. Trước thời điểm đó, Correction 2 vẫn là DRAFT đề xuất.

| ID | Vấn đề | Nội dung hiệu chỉnh | Biên soạn |
|---|---|---|---|
| CR-01 | Lifecycle separation | Tách Translation, Technical Validation, Evidence, Release Eligibility, ExportManifest và Release Approval Decision | Completed |
| CR-02 | Feedback vs Correction | Tách Feedback Disposition và Correction Status | Completed |
| CR-03 | PASS WITH LIMITATIONS | Quy định thẩm quyền, phạm vi, bằng chứng, hiệu lực, tái đánh giá và điều kiện không miễn trừ | Completed |
| CR-04 | G-RA vs Release Approval | G-RA là readiness assessment; R-AP là quyết định Project Owner | Completed |
| CR-05 | DATA-001 v0.4 | Xác định DRAFT/reference-only, không mặc nhiên Approved | Completed |
| CR-06 | QA positioning | QA là chiều kiểm soát xuyên suốt | Completed |

### 8.1. Completion Criteria

Correction Pass 2 hoàn tất về mặt biên soạn khi:
1. Sáu vấn đề CR-01 đến CR-06 được xử lý.
2. Không đồng nhất Translation Approval, Technical Validation, Evidence Verification, Release Eligibility, ExportManifest Freeze, G-RA và R-AP.
3. Không có chấp nhận ngầm đối với PENDING hoặc tự động phát hành từ readiness.
4. Thẩm quyền Project Owner đối với ngoại lệ và Release Approval được xác định.
5. DATA-001 v0.4 không bị gọi là Approved khi trạng thái được ghi nhận là DRAFT.
6. QA được mô tả là hoạt động xuyên suốt.
7. Không có thay đổi ngoài phạm vi.

### 8.2. Review Status

**DRAFT — Correction Pass 2 Completed; Pending Independent Architecture Conformance Review**

Hoàn tất biên soạn không đồng nghĩa PASS của Independent Review, Approved hoặc có hiệu lực thay thế tài liệu trước đó. Project Owner giữ thẩm quyền phê duyệt cuối cùng.

### 8.3. Provenance

- Base document: EU5VH_PROGRAM_ARCHITECTURE_v1.0_CORRECTION_1.md.
- Base branch: docs/program-architecture-v1.0-correction-1.
- Base commit: df1a021c2eef8d90f2ee3162b287e091f8b1d1b5.
- Scope: CR-01 through CR-06 only.
- Localization files: unchanged.
- DATA-001 and DATA-002: unchanged.
- Merge status: not merged.

---

**End of Document**
