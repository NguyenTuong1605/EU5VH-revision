# EU5VH-ORG-004 — Governance & Decision Rights

- **Document ID:** EU5VH-ORG-004
- **Version:** 0.1
- **Status:** DRAFT
- **Owner:** Project Owner
- **Commission:** EU5VH-COMMISSION-ORG-001
- **Last updated:** 2027-01-01

## 1. Lifecycle

| Trạng thái | Ý nghĩa | Quyền chuyển tiếp |
|---|---|---|
| IDEA | Ý tưởng chưa cam kết | Project Owner hoặc AI có thể phân tích |
| DRAFT | Bản đề xuất cần xem xét | Project Owner review |
| PENDING | Đang chờ quyết định | Project Owner quyết định hoặc yêu cầu revise |
| APPROVED | Project Owner đã chấp nhận | Có thể dùng làm baseline hoặc tạo Commission |
| COMMISSIONED | Công việc có thẩm quyền thực thi | Owner hoặc agent thực hiện trong scope |
| IMPLEMENTED | Công việc đã được chuẩn bị hoặc tạo ra | AI/independent reviewer kiểm định |
| VALIDATED | Tiêu chí acceptance đã kiểm tra và evidence đã ghi nhận | Chỉ Project Owner quyết định acceptance/release |

## 2. Quyền quyết định

| Loại quyết định | Thẩm quyền |
|---|---|
| Sửa đổi phạm vi mô hình | Project Owner |
| Approval tài liệu và glossary | Project Owner |
| Commission công việc | Project Owner |
| Thay đổi source `.yml` | Project Owner Commissioned; agent thực thi có giới hạn |
| Thay đổi Data Model/technical specification | Project Owner |
| Đánh giá kỹ thuật | AI và tooling |
| Đánh giá độc lập | AI hoặc reviewer được giao; không tự thay đổi thẩm quyền |
| Nghiệm thu và phát hành | Project Owner |
| Merge tự Agent | Không được phép trừ khi Project Owner cấp quyền cụ thể |

## 3. Approval, Commission và Amendment

Approval và Commission là hai trạng thái khác nhau:

- **Approval** xác nhận một yêu cầu, kiến trúc hoặc thiết kế.
- **Commission** cấp thẩm quyền thực thi trong phạm vi cụ thể.

Thay đổi material đối với tài liệu đã APPROVED phải thông qua amendment/version mới. Thay đổi ngoài Commission phải được báo cáo và chờ quyết định riêng.

## 4. Review và independent audit

Review phải xác minh:

- scope và exclusions;
- traceability;
- technical evidence;
- terminology consistency;
- semantic risk;
- acceptance criteria;
- unresolved issues.

Independent audit không được tự động sửa tài sản production.

## 5. Issue management

Mỗi issue/defect phải ghi:

- evidence;
- severity;
- affected scope;
- source version;
- proposed disposition;
- owner;
- acceptance state.

Issue không được đóng nếu chưa có validation hoặc disposition được ghi nhận.

## 6. Change control

- One change, one reviewable scope.
- Không bulk edit localization `.yml` nếu chưa có Commission.
- Không thay DATA-002 v0.8 trong Commission này.
- Không tự động sửa synthetic/data evidence.
- Generated report phải ghi source, phạm vi, công cụ và hạn chế.

## 7. Release

Release chỉ được xem xét khi:

- technical validation hoàn tất;
- semantic and terminology review hoàn tất;
- game integration testing đã được thực hiện hoặc gap được ghi rõ;
- acceptance criteria đã được nghiệm thu;
- Project Owner đã ghi quyết định phát hành.
