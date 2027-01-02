# Lô 56: cảnh báo nâng cấp công trình

**Status:** Đã dịch 4 nhãn/mô tả UI trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `BUILDING_LEVEL_BASE_JANISSARY_BARRACKS`
- `BUILDING_MASS_UPGRADE_REMAINING_BL`, `_PROD`
- `BUILDING_POTENTIAL_PROFIT_PER_LEVEL_INFO_HEADER`

Giữ nguyên mọi scope, biến số, thẻ màu và token; không thay đổi key hay source.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.629 trước / 1.625 sau; 4 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.173 trước / 138.169 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 4 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt trong file; không tự phê duyệt.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
