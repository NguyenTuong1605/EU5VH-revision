# EU5VH-COMMISSION-ORG-001-CORRECTION-001

- **Tên Commission:** Operational Governance Correction Pass
- **Trạng thái:** COMMISSIONED
- **Commission cha:** EU5VH-COMMISSION-ORG-001
- **Decision ID:** EU5VH-DEC-ORG-CORRECTION-001
- **Approved by:** Project Owner
- **Được phê duyệt:** 2027-01-01
- **Decision evidence:** [EU5VH-DEC-ORG-CORRECTION-001](./EU5VH-DEC-ORG-CORRECTION-001.md)
- **Owner:** Project Owner
- **Mô hình:** One-Person + AI Localization Organization

## Mục tiêu

Sửa các lỗi P0 và P1 được xác định trong Independent Architecture Review của PR #11, giữ đúng năm deliverables hiện hữu và không thay đổi Foundation đã approved.

## Phạm vi

1. Tách Internal Cross-check khỏi Independent Review.
2. Bổ sung Copilot Coding Agent và Conditional Independent Reviewer vào RACI.
3. Tách lifecycle theo loại đối tượng và bảo toàn ranh giới DATA-002 v0.8.
4. Hoàn thiện traceability cho Commission và approval evidence.
5. Làm rõ hai lớp QA độc lập trong workflow.
6. Bổ sung evidence và disposition rule cho Operational Readiness.
7. Không thực hiện phần mềm quản lý hoặc lifecycle engine.

## Giới hạn

- Không sửa DATA-001, DATA-002, localization `.yml`, test corpus hoặc tài liệu Foundation đã approved.
- Không tự chuyển deliverable sang `APPROVED`.
- Không merge hoặc release.
- Không mở rộng phạm vi dịch thuật.

## Acceptance criteria

- Không còn finding P0 còn mở.
- Các finding P1 được xử lý hoặc có residual-risk disposition của Project Owner.
- Tất cả thay đổi còn nằm trong `documentation/organization/`.
- Traceability và evidence cho Commission/revision được ghi nhận.
- Tài liệu qua Independent Architecture Review lần hai trước approval.
