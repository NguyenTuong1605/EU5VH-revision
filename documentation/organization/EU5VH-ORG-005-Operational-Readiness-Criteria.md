# EU5VH-ORG-005 — Operational Readiness Criteria

- **Document ID:** EU5VH-ORG-005
- **Version:** 0.2
- **Status:** APPROVED
- **Approval decision:** EU5VH-DEC-ORG-APPROVAL-001
- **Approved by:** Project Owner
- **Approval date:** 2027-01-01
- **Owner:** Project Owner
- **Commission:** EU5VH-COMMISSION-ORG-001
- **Last updated:** 2027-01-01

## 1. Mục tiêu

Tài liệu xác định khi nào mô hình vận hành EU5VH đã sẵn sàng để mở rộng Translation Production.

Operational readiness không đồng nghĩa với Approved hoặc Commission giai đoạn dịch mới.

## 2. Tập nghiệm thu

Mỗi tiêu chí trong checklist phải được ghi theo các trường:

- **Evidence:** tài liệu, file, report, commit hoặc kết quả kiểm thử cụ thể.
- **Provider:** chủ thể cung cấp evidence.
- **Verifier:** chủ thể kiểm tra evidence.
- **Disposition:** `PASS`, `NOT_APPLICABLE`, `OPEN` hoặc `RESIDUAL_RISK_ACCEPTED`.
- **Owner:** chủ thể chịu trách nhiệm chốt hoặc xử lý gap.
- **Acceptance link:** PR/Issue/Decision/Commission liên quan.

`NOT_APPLICABLE` cần có lý do. `OPEN` không đủ để kết luận `READY_FOR_REVIEW`. `RESIDUAL_RISK_ACCEPTED` chỉ được ghi khi Project Owner đã disposition residual risk.

### 2.1 Governance

- [ ] Operational Model Charter đã được Project Owner xem xét.
- [ ] Role và responsibility matrix đã rõ.
- [ ] Workflow end-to-end đã được thống nhất.
- [ ] Decision rights và status lifecycle đã có ghi nhận.
- [ ] Không còn mơ hồ về quyền approval, Commission và release.

### 2.2 Traceability

- [ ] Artifact có ID, version, status và owner.
- [ ] Commission và deliverables được liên kết.
- [ ] Issue/PR/commit có thể truy xuất yêu cầu và acceptance.
- [ ] Không suy diễn approval từ commit hoặc PASS.

### 2.3 Technical readiness

- [ ] Reproducible tooling hoặc quy trình kiểm tra đã được xác định.
- [ ] Cách xử lý source migration và key drift đã rõ.
- [ ] Token, variable, formatting và syntax checks được xác định.
- [ ] Regression evidence có thể tái lập.

### 2.4 Terminology readiness

- [ ] Quy trình proposal và approval thuật ngữ đã rõ.
- [ ] Boundaries của glossary và DATA-002 được bảo toàn.
- [ ] Quy tắc inheritance và standardization đã được nêu.
- [ ] Không coi Draft terminology là binding.

### 2.5 Translation production readiness

- [ ] Domain/batch sizing được xác định.
- [ ] Context đủ để dịch hoặc quy trình escalation rõ ràng.
- [ ] Independent review và semantic QA có quy trình.
- [ ] Acceptance criteria cho từng batch được ghi nhận.
- [ ] Không bắt đầu dịch hàng loạt chỉ vì nhu cầu “translation production”.

### 2.6 Integration readiness

- [ ] Quy trình tích hợp localization đã rõ.
- [ ] Source game version và target build được ghi nhận.
- [ ] Game testing owner và evidence được xác định.
- [ ] Hiển thị, wrap, overflow, context và runtime errors có tiêu chí.

### 2.7 Release readiness

- [ ] Rollback hoặc recovery plan được xác định.
- [ ] Versioning và release notes có quy trình.
- [ ] RACI và thẩm quyền phát hành đã rõ.
- [ ] Dữ liệu acceptance và unresolved issues đã được tổng hợp.

## 3. Quyết định readiness

Trạng thái readiness phải được ghi nhận thành một trong hai dạng:

- `NOT_READY`: còn gap trong criterion hoặc evidence;
- `READY_FOR_REVIEW`: evidence đã đủ để Project Owner đánh giá.

Chỉ Project Owner mới được xác nhận `APPROVED` hoặc `COMMISSIONED` cho giai đoạn dịch tiếp theo.

Điều kiện tối thiểu để kết luận `READY_FOR_REVIEW`:

- Không có `OPEN` P0 và không có P1 chưa disposition.
- Mỗi criterion đều có evidence, provider, verifier, disposition và owner.
- `NOT_APPLICABLE` có lý do ghi nhận.
- `OPEN` không đủ để kết luận `READY_FOR_REVIEW`.
- `RESIDUAL_RISK_ACCEPTED` chỉ tồn tại khi có acceptance record của Project Owner.
- Independent Review đã hoàn tất hoặc `Independent Review Unavailable` đã được Project Owner disposition.

Project Owner có thể chuyển `READY_FOR_REVIEW` sang `APPROVED` hoặc `NOT_READY`; chưa có evidence đầy đủ thì không được chuyển thẳng sang Commission.
