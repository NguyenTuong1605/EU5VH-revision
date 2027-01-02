# Lô 41: chú giải mức độ và khả năng tiếp cận

**Status:** Đã dịch 7 nhãn trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `LEGEND_KEY_INTEGRATE_LOW`, `LEGEND_KEY_INTEGRATE_HIGH`
- `LEGEND_KEY_PROMOTE_RELIGION_LOW`, `LEGEND_KEY_PROMOTE_RELIGION_HIGH`
- `LEGEND_KEY_MARKET_ACCESS_LOW`, `LEGEND_KEY_MARKET_ACCESS_PARTIAL`, `LEGEND_KEY_MARKET_ACCESS_FULL`

Giữ nguyên `[religion|e]` và các tỷ lệ phần trăm; không thay đổi key hay source.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.735 trước / 1.728 sau; 7 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.279 trước / 138.272 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 7 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt trong file; không tự phê duyệt.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
