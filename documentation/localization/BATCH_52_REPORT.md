# Lô 52: cảnh báo vận tải và xây dựng

**Status:** Đã dịch 5 chuỗi UI trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `AUTO_TRANSPORT_DIALOG_CAPACITY_WARNING`
- `BUILDING_TYPE_IN_MEGALOPOLIS`
- `BUILDING_HAS_NO_EMPLOYED_CANNOT_SUBSIDIZE`
- `BUILDING_IN_ALL_POSSIBLE_MARKETS_TITLE`
- `BUILDING_IN_LOCATION_ACTION_ALT`

Giữ nguyên `@trigger_no!`, các biến `[POP_TYPE.GetName]`, `[BuildingType.GetNameWithNoTooltip]`, `[Location.GetName]`, `[ShowLocationRankName('megalopolis')]` và `#T...#!`; không thay đổi key hay source.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.651 trước / 1.646 sau; 5 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.195 trước / 138.190 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 5 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt trong file; không tự phê duyệt.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
