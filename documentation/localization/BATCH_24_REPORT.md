# Lô 24: lựa chọn nhân vật hứa hôn

**Status:** Đã dịch 3 nhãn/tooltip trong `actions_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `SELECT_CHARACTER_TO_BETROTH`
- `SELECT_CHARACTER_TO_BETROTH_TT`
- `SELECT_THEIR_CHARACTER_BETROTHAL`

Giữ nguyên `[CHARACTER.GetName]`, `[betrothal|e]` và `[COUNTRY.GetName]`. Dùng thuật ngữ “hứa hôn” theo bản dịch khái niệm hiện có. Không thay đổi key hay source.

## Kiểm tra lô

- `actions_l_english.yml`: 1.384 key trước / 1.384 sau.
- Exact nonempty English matches trong file: 255 trước / 252 sau; 3 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.374 trước / 138.371 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 3 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 13 protected-token findings chưa duyệt ở các key khác; 0 empty chưa duyệt và 0 key thiếu.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt; không tự phê duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
