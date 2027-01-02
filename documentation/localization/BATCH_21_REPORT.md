# Lô 21: menu và thao tác của đẳng cấp

**Status:** Đã dịch 7 nhãn trong `actions_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `ESTATE_ACTIONS_MENU_T`, `ESTATE_ACTIONS_LATERALVIEW_T`
- `press_estate_private_regiments_action`, `PRESS_ESTATE_PRIVATE_REGIMENTS_ACTION_T`
- `ask_for_extra_levies`, `ASK_FOR_EXTRA_LEVIES_T`, `ask_for_extra_levies_cooldown`

Giữ nguyên `[EstateActionsLateralView.GetEstate.GetNameWithNoTooltip]`. Không thay đổi key hay source.

## Kiểm tra lô

- `actions_l_english.yml`: 1.384 key trước / 1.384 sau.
- Exact nonempty English matches trong file: 271 trước / 264 sau; 7 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.390 trước / 138.383 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 7 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 13 protected-token findings chưa duyệt ở các key khác; 0 empty chưa duyệt và 0 key thiếu.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt; không tự phê duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
