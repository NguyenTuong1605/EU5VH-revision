# Lô 64: chú giải phong trào

**Status:** Đã dịch 5 nhãn bản đồ trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `LEGEND_KEY_MOVEMENTS_ABOVE_SPREAD_THRESHOLD`
- `LEGEND_KEY_MOVEMENTS_BELOW_SPREAD_THRESHOLD`
- `LEGEND_KEY_MOVEMENTS_DOMINANT`
- `LEGEND_KEY_MOVEMENTS_NONE`
- `LEGEND_KEY_MOVEMENTS_NO_PRESENCE`

Không thay đổi key hay source.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.555 trước / 1.550 sau; 5 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.099 trước / 138.094 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 5 giá trị không rỗng; không có protected-token lệch trong lô.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt trong file; không tự phê duyệt.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
