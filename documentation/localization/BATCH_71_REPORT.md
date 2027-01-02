# Lô 71: chú giải triều đại kế vị

**Status:** Đã dịch 3 nhãn bản đồ trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `DYNASTY_MAPMODE_SUCCESSION_CONCEPT`
- `LEGEND_KEY_DYNASTY_NO_DYNASTY`
- `LEGEND_KEY_DYNASTY_STRIPED`

Không thay đổi key hay source.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.514 trước / 1.511 sau; 3 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.058 trước / 138.055 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 3 giá trị không rỗng; không có protected-token lệch trong lô.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt trong file; không tự phê duyệt.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
