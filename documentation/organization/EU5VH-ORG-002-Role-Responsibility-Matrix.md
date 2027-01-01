# EU5VH-ORG-002 — Role & Responsibility Matrix

- **Document ID:** EU5VH-ORG-002
- **Version:** 0.1
- **Status:** DRAFT
- **Owner:** Project Owner
- **Commission:** EU5VH-COMMISSION-ORG-001
- **Last updated:** 2027-01-01

## 1. Ma trận trách nhiệm

| Hoạt động | Project Owner | AI Localization Partner | Automated Tooling |
|---|---|---|---|
| Định hướng chiến lược | A/R | C | I |
| Quyết định kiến trúc | A | R/C | — |
| Phê duyệt tài liệu | A | C | — |
| Commission công việc | A | C | — |
| Phân tích source và cơ chế game | I | A/R | C |
| Dịch và hiệu đính | I | A/R | C |
| Quản trị Glossary | A | R | C |
| Kiểm tra kỹ thuật hàng loạt | I | A/R | R |
| Independent review | C | R/A | C |
| Kiểm thử trong game | A/R | C | — |
| Nghiệm thu và phát hành | A/R | C | C |

**Chú thích:** A = Accountable, R = Responsible, C = Consulted, I = Informed.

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

Tooling không thay thế đánh giá ngữ nghĩa, lịch sử hoặc hiển thị trong game.

## 5. Quyền truy cập

AI chỉ được truy cập và thao tác trên các tài nguyên:

- nằm trong repository/workspace được cung cấp;
- đã được cấp quyền rõ ràng;
- thuộc phạm vi Commission;
- không yêu cầu credential hoặc secret ngoài quy trình được phép.

GitHub write operations, game execution, release và merge cần quyền hoặc phê duyệt cụ thể.
