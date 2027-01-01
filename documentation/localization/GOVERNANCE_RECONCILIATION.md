# Đối chiếu nhánh dịch với ORG-001..004 và ROP-001 trên main

**Status:** Draft. Ngày: 2027-01-01. Đối chiếu theo các mục liên quan, không phải audit toàn văn.

| Yêu cầu | Hiện trạng nhánh dịch |
|---|---|
| Vai trò AI Localization Partner (dịch, thuật ngữ, QA) | Claude thực hiện theo COMMISSION.md |
| Commission trước khi bulk edit `.yml` | Có COMMISSION.md; chưa có mã và định dạng theo chuẩn Commission của tổ chức |
| Glossary: Project Owner Approved | Phù hợp (APPROVED_TERMS.md) |
| Independent Review | **Unavailable**; chỉ có internal cross-check |
| Agent không tự merge | Phù hợp |
| Nhánh `feat/`, PR xếp chồng nêu rõ phụ thuộc | Phù hợp |
| Thử trong game trước release | Chưa thực hiện |

## Cần Project Owner quyết định
1. COMMISSION.md đủ làm Commission chính thức, hay cần lập theo mã của tổ chức?
2. Chấp nhận residual risk khi không có Independent Review, hay chỉ định reviewer?

## Liên quan
PR #22 (công cụ kiểm kê key) có thể dùng để kiểm chứng lại báo cáo migration của PR #9.
