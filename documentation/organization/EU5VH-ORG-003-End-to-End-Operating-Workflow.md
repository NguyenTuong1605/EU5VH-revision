# EU5VH-ORG-003 — End-to-End Operating Workflow

- **Document ID:** EU5VH-ORG-003
- **Version:** 0.2
- **Status:** APPROVED
- **Approval decision:** EU5VH-DEC-ORG-APPROVAL-001
- **Approved by:** Project Owner
- **Approval date:** 2027-01-01
- **Owner:** Project Owner
- **Commission:** EU5VH-COMMISSION-ORG-001
- **Last updated:** 2027-01-01

## 1. Chuỗi xử lý chuẩn

```text
Source / Requirement
  -> Intake & Scope
  -> Analysis
  -> Proposal / Draft
  -> Technical Validation
  -> Terminology & Semantic Review
  -> Project Owner Approval
  -> Commission
  -> Implementation
  -> Internal Cross-check
  -> Independent Review hoặc Independent Review Unavailable disposition
  -> Review & Regression
  -> Game Integration Testing
  -> Acceptance
  -> Release
  -> Maintenance
```

## 2. Các bước

### 2.1 Intake

Xác định source version, mục tiêu, phạm vi, dependency và dữ liệu đầu vào.

### 2.2 Analysis

Phân tích source, key, cơ chế, context, biến, token và thuật ngữ liên quan.

### 2.3 Draft production

AI tạo bản dịch hoặc tài liệu ở trạng thái `DRAFT`. Nội dung có thể được thay đổi mà không coi là approved.

### 2.4 Technical validation

Automated tooling kiểm tra:

- cấu trúc file;
- key và duplicate;
- token/variable;
- formatting tags;
- escaped characters;
- source-derived changes.

Một kết quả PASS chỉ là bằng chứng kiểm tra kỹ thuật.

Technical validation có thể chạy song song với semantic and terminology review. Việc đặt technical validation trước trong sơ đồ workflow là thứ tự quy trình đề xuất, không tạo quan hệ phụ thuộc bắt buộc.

### 2.5 Semantic and terminology review

Rà soát:

- độ chính xác ngữ nghĩa;
- context;
- tính nhất quán thuật ngữ;
- lịch sử và đặc thù game;
- đọc mượt và phù hợp giao diện.

Semantic and terminology review được thực hiện độc lập với technical validation. Mỗi lớp phải hoàn tất hoặc có residual-risk disposition trước acceptance.

### 2.5.1 Internal Cross-check

AI hoặc Copilot thực hiện kiểm tra nội bộ trên output do họ tạo hoặc triển khai. Internal cross-check không phải Independent Review.

### 2.5.2 Independent Review

Conditional Independent Reviewer phải không tham gia tạo hoặc thực thi output được đánh giá. Nếu không có điều kiện độc lập, ghi `Independent Review Unavailable` kèm residual risk và đề xuất disposition cho Project Owner.

### 2.6 Approval

Project Owner xác nhận quyết định chính thức bằng approval record. AI chỉ đưa khuyến nghị.

### 2.7 Commission

Commission chỉ được tạo sau khi objective, scope, exclusions, deliverables và acceptance criteria đã rõ.

### 2.8 Implementation

Thực hiện trong branch tách biệt. Không mở rộng scope hoặc sửa tài sản ngoài phạm vi.

### 2.9 Review

Review implementation độc lập với approved requirement và commission.

### 2.10 Game integration

Tích hợp bản dịch vào môi trường game và kiểm tra hiển thị, ngữ cảnh, length, wrap và lỗi runtime.

### 2.11 Acceptance and release

Chỉ Project Owner mới nghiệm thu và phát hành. Validation kỹ thuật không thay thế acceptance.

## 3. Quy tắc chuyển giai đoạn

Không chuyển sang giai đoạn kế tiếp nếu:

- acceptance criteria chưa được thỏa mãn;
- evidence chưa được ghi nhận;
- scope thay đổi chưa có approval;
- unresolved issue thuộc lớp ngữ nghĩa hoặc game integration;
- tài liệu bắt buộc chưa có trạng thái phù hợp.
