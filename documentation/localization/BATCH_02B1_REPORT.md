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

## Coalition = Liên quân (Owner duyệt 2027-01-02)
- Áp cho cơ chế Coalition trong game: khái niệm, giao diện ngoại giao, hiệp ước chống liên quân, trigger, thành tựu; 55 key đổi.
- Lời văn lịch sử và sự kiện nói về một liên minh nói chung vẫn giữ "liên minh".
- Các sửa này chỉ được kiểm tự động, chưa qua internal cross-check.
- Chưa xử lý: `DEFENDERS_CATHOLICISM` / `DEFENDERS_HUSSITISM` dịch sai nghĩa từ trước.

## Còn lại
- `diplomacy_l_english.yml` (lô 2b-2).
