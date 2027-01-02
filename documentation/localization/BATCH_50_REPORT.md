# Lô 50: bộ lọc mục tiêu ngoại giao

**Status:** Đã dịch 9 nhãn/mô tả trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `AUTOMATE_DIPLO_IMPROVE_RELATIONS_PRESET_SUBJECTS`, `_ALLIES`, `_NEIGHBORS`, `_OUTRAGED`, `_CLEAR`
- `AUTOMATE_DIPLO_IMPROVE_RELATIONS_PRESET_SUBJECTS_DESC`, `_ALLIES_DESC`, `_NEIGHBORS_DESC`, `_CLEAR_DESC`

Giữ nguyên nội dung `_OUTRAGED_DESC` đã có bản dịch; không sửa các giá trị đã dịch khác.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.668 trước / 1.659 sau; 9 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.212 trước / 138.203 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 9 giá trị không rỗng; không có protected-token lệch trong lô.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt trong file; không tự phê duyệt.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
