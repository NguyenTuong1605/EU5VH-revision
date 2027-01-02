# EU5VH-ORG-004 — Governance & Decision Rights

- **Document ID:** EU5VH-ORG-004
- **Version:** 0.2
- **Status:** APPROVED
- **Approval decision:** EU5VH-DEC-ORG-APPROVAL-001
- **Approved by:** Project Owner
- **Approval date:** 2027-01-01
- **Owner:** Project Owner
- **Commission:** EU5VH-COMMISSION-ORG-001
- **Last updated:** 2027-01-01

## 1. Trạng thái theo loại đối tượng

ORG-004 không định nghĩa lifecycle tổng hợp hoặc lifecycle engine. Trạng thái được áp dụng độc lập theo loại đối tượng.

### 1.1 Document và Decision

| Trạng thái | Ý nghĩa |
|---|---|
| IDEA | Ý tưởng hoặc option chưa cam kết |
| DRAFT | Bản đề xuất cần xem xét |
| PENDING | Đang chờ Project Owner quyết định |
| APPROVED | Project Owner đã chấp nhận tài liệu hoặc yêu cầu |

### 1.2 Commission và Execution

| Trạng thái | Ý nghĩa |
|---|---|
| COMMISSIONED | Project Owner đã cấp thẩm quyền thực thi trong scope |
| IMPLEMENTED | Công việc được Commission đã được tạo ra hoặc thực hiện |

### 1.3 Validation và Acceptance

| Trạng thái | Ý nghĩa |
|---|---|
| VALIDATED | Kết quả kiểm định đã kiểm tra được tiêu chí phù hợp và evidence đã ghi nhận |
| ACCEPTED | Project Owner đã nghiệm thu theo criteria |
| RELEASED | Project Owner đã quyết định phát hành |

`VALIDATED` không đồng nghĩa với `ACCEPTED` hay `RELEASED`.

Một tài liệu có thể là `APPROVED` trong khi Commission triển khai vẫn chưa `IMPLEMENTED`.

## 1.4 Ranh giới với DATA-002

ORG-004 không thay thế DATA-002 v0.8. Những state, lifecycle và quy tắc dữ liệu thuộc phạm vi DATA-002 tiếp tục tuân theo DATA-002. ORG-004 chỉ quy định traceability và thẩm quyền vận hành ở cấp tổ chức.

Các Known Architecture Limitations của Commission và Foundation tiếp tục có hiệu lực.

## 2. Quyền quyết định

| Loại quyết định | Thẩm quyền |
|---|---|
| Sửa đổi phạm vi mô hình | Project Owner |
| Approval tài liệu và glossary | Project Owner |
| Commission công việc | Project Owner |
| Thay đổi source `.yml` | Project Owner Commissioned; agent thực thi có giới hạn |
| Thay đổi Data Model/technical specification | Project Owner |
| Đánh giá kỹ thuật | AI và tooling |
| Internal cross-check | AI hoặc Copilot tham gia tạo/thực thi output |
| Independent Review | Conditional Independent Reviewer không tham gia tạo output |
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
