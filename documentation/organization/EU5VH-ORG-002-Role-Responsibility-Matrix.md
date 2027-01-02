# EU5VH-ORG-002 — Role & Responsibility Matrix

- **Document ID:** EU5VH-ORG-002
- **Version:** 0.2
- **Status:** APPROVED
- **Approval decision:** EU5VH-DEC-ORG-APPROVAL-001
- **Approved by:** Project Owner
- **Approval date:** 2027-01-01
- **Owner:** Project Owner
- **Commission:** EU5VH-COMMISSION-ORG-001
- **Last updated:** 2027-01-01

## 1. Ma trận trách nhiệm

| Hoạt động | Project Owner | AI Localization Partner | Copilot Coding Agent | Automated Tooling | Conditional Independent Reviewer |
|---|---|---|---|---|---|
| Định hướng chiến lược | A | R/C | I | — | C |
| Quyết định kiến trúc | A | R | C | — | C |
| Phê duyệt tài liệu | A | C | C | — | C |
| Commission công việc | A | C | I | — | C |
| Phân tích source và cơ chế game | I | A/R | C | R/C | C |
| Dịch và hiệu đính | I | A/R | C | C | C |
| Quản trị Glossary | A | R | C | C | C |
| Kiểm tra kỹ thuật hàng loạt | I | A/R | C | R | C |
| Internal cross-check | I | R | R nếu được giao | R/C cho deterministic checks | C |
| Independent Review | I | C | C | C | A/R về chất lượng review; không phải acceptance |
| Independent Review unavailable | A | R để ghi residual risk | C | C | N/A |
| Kiểm thử trong game | A/R | C | C nếu được ủy quyền | C | C |
| Nghiệm thu và phát hành | A/R | C | C | C | C |

**Chú thích:** A = Accountable, R = Responsible, C = Consulted, I = Informed. `A/R` chỉ cho thấy accountability và responsibility chuyên môn, không trao quyền phê duyệt ngoài cột Project Owner.

## 1.1 Phân tách review

- **Internal Cross-check:** chủ thể tham gia tạo hoặc triển khai output thực hiện kiểm tra nội bộ. Kết quả hỗ trợ phát hiện lỗi nhưng không thay thế Independent Review.
- **Independent Review:** do Conditional Independent Reviewer thực hiện. Reviewer không được tham gia tạo, sửa hoặc thực thi output được review.
- `A/R` của Independent Reviewer chỉ xác định trách nhiệm thực hiện review và chịu trách nhiệm về chất lượng báo cáo review. Acceptance cuối cùng thuộc Project Owner.
- Nếu không có reviewer độc lập, trạng thái phải ghi `Independent Review Unavailable`, kèm residual risk, evidence gap và recommendation cho Project Owner. Nội dung chưa thể được coi là approved hoặc accepted chỉ dựa trên internal cross-check.

## 1.2 Copilot Coding Agent

Copilot Coding Agent là công cụ thực thi repository được ủy quyền trong phạm vi Commission. Copilot có thể chỉnh sửa documentation hoặc file được Commission rõ ràng, nhưng không được tự approve, merge, Commission hoặc mở rộng scope.

## 2. Project Owner

Project Owner chịu trách nhiệm:

- phê duyệt điều lệ, phạm vi và thay đổi quan trọng;
- quyết định thuật ngữ có tính binding;
- Commission công việc và xác định giới hạn;
- cấp hoặc cho phép truy cập tài nguyên cần thiết;
- chạy hoặc tổ chức kiểm thử trong game;
- đánh giá kết quả thực tế;
- nghiệm thu và quyết định phát hành.

## 3. AI Localization Partner

AI Localization Partner chịu trách nhiệm:

- phân tích dữ liệu, source và cơ chế game;
- thiết kế quy trình và tài liệu triển khai;
- dịch, hiệu đính và duy trì nhất quán thuật ngữ;
- phát hiện rủi ro và phản biện kiến trúc;
- thiết kế validator, test plan và regression checks;
- phân tích diff, commit, PR và audit evidence;
- báo cáo rõ bằng chứng, giả định và giới hạn.

AI không được tự xác nhận approval, Commission hoặc release.

## 4. Automated Tooling

Tooling có thể thực hiện:

- đối chiếu key và source;
- kiểm tra token, cú pháp và cấu trúc;
- chạy regression tests;
- tạo báo cáo tái lập;
- phát hiện inconsistency và drift.

Trong Internal Cross-check, tooling chỉ thực hiện deterministic checks và tạo evidence. Tooling không thực hiện semantic review, không quyết định tính chính xác ngôn ngữ hoặc lịch sử, và không kết luận chất lượng bản dịch.

Tooling không thay thế đánh giá ngữ nghĩa, lịch sử hoặc hiển thị trong game.

## 5. Quyền truy cập

AI chỉ được truy cập và thao tác trên các tài nguyên:

- nằm trong repository/workspace được cung cấp;
- đã được cấp quyền rõ ràng;
- thuộc phạm vi Commission;
- không yêu cầu credential hoặc secret ngoài quy trình được phép.

GitHub write operations, game execution, release và merge cần quyền hoặc phê duyệt cụ thể.
