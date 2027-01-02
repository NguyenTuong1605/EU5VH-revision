# Lô 2b-1: giao diện trạng thái ngoại giao và tương tác thuộc quốc

**Status:** Implemented, chưa Validated; chưa thử trong game.

## Đã làm
- Rà `diplomatic_status` và phần chưa làm ở lô 2a của `subject_interactions`. Tổng 128 key đổi trong 5 file.
- Sửa câu dịch sai nghĩa hoặc đảo chiều, dịch key còn tiếng Anh, thay thuật ngữ cũ bằng thuật ngữ đã duyệt, sửa hai chuỗi hỏng mã (`[3]`, `[#8#...]`).
- Khái niệm sửa lỗi rõ ràng: Favors = Ân huệ; Betrothal = Hứa hôn; Sect = Giáo phái; Court Language = Ngôn ngữ cung đình; Advance = Tiến bộ; Action = Hành động; Military Access = Quyền tiếp cận quân sự; Turkic = Turk (trước đó là "tiếng Thổ Nhĩ Kỳ"; ảnh hưởng mọi câu dùng `$turkic_group$`).
- Khác biệt mã có chủ ý: `[annexed|e]` -> `[annex|e]` trong bốn mô tả.

## Kiểm tra
- Source và bản Việt: cùng 253.403 key, không thêm, không mất.
- Internal cross-check bằng một phiên AI phụ, một lượt; các lỗi nêu ra đã sửa. Theo ORG-002/003: **Independent Review Unavailable**. Các sửa sau lượt này chỉ được kiểm tự động.

## Pending (chờ Owner duyệt, chưa áp dụng)
| Thuật ngữ | Hiện tại | Đề xuất |
|---|---|---|
| Coalition | Liên minh (trùng Alliance) | Liên quân |

## Còn lại
- `diplomacy_l_english.yml` (lô 2b-2).
