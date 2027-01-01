# EU5VH-ORG-001 — Operational Model Charter

- Document ID: EU5VH-ORG-001
- Version: 0.3
- Status: APPROVED
- Previous approved version: 0.2
- Approval decision: EU5VH-DEC-ORG-APPROVAL-002
- Amendment Commission: EU5VH-COMMISSION-GOV-002
- Owner: Project Owner
- Applies to: Toàn bộ hoạt động EU5VH
- Last updated: 2027-01-01

> Version 0.3 is approved as a narrow amendment correcting the repository-policy reference. It supersedes version 0.2 as the current approved version; no other organizational provision is amended.

## 1. Mục đích

Điều lệ này quy định mục tiêu, phạm vi, nguyên tắc và giới hạn của mô hình **One-Person + AI Localization Organization**. Mục tiêu cuối cùng là tạo và duy trì bản Việt hóa EU5 hoàn chỉnh, chất lượng cao, ổn định và tương thích qua nhiều phiên bản game.

## 2. Mô hình tổ chức

Dự án có hai chủ thể chủ đạo:

| Chủ thể | Vai trò |
|---|---|
| Project Owner | Sở hữu dự án, ra quyết định cuối cùng, phê duyệt, Commission, nghiệm thu và phát hành |
| AI Localization Partner | Phân tích, kiến trúc, dịch, hiệu đính, quản trị thuật ngữ, QA, kiểm định và tư vấn kỹ thuật |

Automated Tooling là năng lực thực thi của mô hình, không phải chủ thể sở hữu quyền quyết định.

**Copilot Coding Agent** là công cụ thực thi repository tùy chọn. Vai trò này chỉ được kích hoạt trong một Commission rõ ràng, tuân theo **Repository Operating Policy** (khi được Project Owner phê duyệt), không tự approve, merge, Commission hoặc mở rộng phạm vi. Khi không được sử dụng, AI Localization Partner vẫn thực hiện phân tích, thiết kế và chuẩn bị tài liệu trong giới hạn truy cập được cấp.

## 3. Sáu chức năng logic

1. Architecture & Governance
2. Source Intelligence
3. Translation Production
4. Terminology Management
5. Quality Assurance & Technical Validation
6. Integration, Release & Maintenance

Các chức năng này không tạo thành sáu nhân sự độc lập.

## 4. Nguyên tắc bắt buộc

- Project Owner giữ quyền quyết định cuối cùng.
- AI không tự phê duyệt quyết định thuộc thẩm quyền Project Owner.
- `IDEA`, `DRAFT`, `PENDING`, `APPROVED`, `COMMISSIONED`, `IMPLEMENTED` và `VALIDATED` phải được phân biệt.
- Các trạng thái quản trị trong tài liệu organization chỉ áp dụng ở mức tài liệu, quyết định, Commission, thực thi và kết quả kiểm định.
- Chúng không thay thế hoặc suy đoán vòng đời dữ liệu được quy định bởi DATA-002.
- Documentation review nội bộ không thay thế Independent Review do chủ thể không tham gia tạo ra output.
- Không xem kết quả phân tích, bản nháp, commit hoặc kiểm thử PASS là approval.
- Tự động hóa các tác vụ có quy tắc rõ ràng và dữ liệu kiểm chứng được.
- Phán đoán ngữ nghĩa, lịch sử hoặc trải nghiệm game phải có đánh giá phù hợp.
- Không xây dựng hạ tầng phức tạp hơn nhu cầu sản xuất và bảo trì.
- Kiểm tra kỹ thuật, đánh giá ngữ nghĩa và kiểm thử trong game là ba lớp kiểm định riêng biệt.

## 5. Phạm vi

Điều lệ áp dụng cho kiến trúc, source, thuật ngữ, bản dịch, QA, tích hợp, phát hành và bảo trì EU5VH.

Điều lệ không:
- thay đổi Data Model hiện hành;
- tự động mở rộng phạm vi dịch thuật;
- chuyển quyền quyết định cho AI hoặc công cụ;
- thay thế nghiệm thu thực tế trong game.

## 6. Các tiêu chí thành công

- Luồng công việc có thể được tái tạo.
- Thẩm quyền và quyền quyết định rõ ràng.
- Mỗi thay đổi có phạm vi, bằng chứng và trạng thái.
- Translation Production được ưu tiên sau khi nền tảng được chứng minh.
- Bản phát hành có thể nghiệm thu kỹ thuật, ngữ nghĩa và trong game.

## 7. Change history

| Version | Date | Status | Change |
|---|---|---|---|
| 0.2 | 2027-01-01 | APPROVED — Superseded | Approved organizational baseline under EU5VH-DEC-ORG-APPROVAL-001. |
| 0.3 | 2027-01-01 | APPROVED — Current | Narrow amendment approved under EU5VH-DEC-ORG-APPROVAL-002: replace obsolete Repository Governance reference with Repository Operating Policy reference. No other organizational provision changed. |
