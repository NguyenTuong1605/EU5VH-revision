# Lô 38: chú giải xây dựng và công trình

**Status:** Đã dịch 8 nhãn giao diện trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `LEGEND_KEY_LOCATION_RANK_COULD_BE`
- `LEGEND_KEY_UNDER_CONSTRUCTION`, `LEGEND_KEY_BUILD_CAN_BUILD`, `LEGEND_KEY_BUILD_CAN_BUILD_SUBJECT`
- `LEGEND_KEY_BUILD_CAN_UPGRADE`, `LEGEND_KEY_BUILD_CANT_BUILD`, `LEGEND_KEY_BUILD_FULLY_BUILT`, `LEGEND_KEY_BUILD_FILTERED_OUT`

Giữ nguyên `$RANK$` và `[subject|e]`. Không thay đổi key hay source.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.758 trước / 1.750 sau; 8 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.302 trước / 138.294 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 8 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt trong file; không tự phê duyệt.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
