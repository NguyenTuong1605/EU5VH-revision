# Lô 83: gợi ý nâng cấp quyền đô thị

**Status:** Đã dịch 2 nhãn trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `TOWN_RIGHTS_UPGRADES_TO`
- `TOWN_RIGHTS_CAN_UPGRADE_NOW`

Giữ nguyên chính xác placeholder động `[TOWN_RIGHTS_TYPE.GetName]` và icon trigger `@trigger_yes!`.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.425 trước / 1.423 sau.
- Exact nonempty source-target matches còn lại toàn bộ: 137.968 trước / 137.966 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 2 giá trị không rỗng; placeholder/icon token multisets khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt; `git diff --check` đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt.
- Gate toàn phạm vi thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
