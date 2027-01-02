# Lô 75: nhãn chọn và điều hướng giao diện

**Status:** Đã dịch 7 nhãn UI trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `SELECT_MARKET_HEADER`
- `SELECT_UNIT_HEADER`
- `SELECT_UNITS_HEADER`
- `SELECT_HOLY_SITE_HEADER`
- `LATERAL_VIEW_HISTORY_HEADER`
- `PLAYER_MODIFIERS_HEADER`
- `SELECT_FILTERS_HEADER`

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.492 trước / 1.485 sau.
- Exact nonempty source-target matches còn lại toàn bộ: 138.035 trước / 138.028 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 7 giá trị không rỗng; protected-token multiset khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt; `git diff --check` đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt.
- Gate toàn phạm vi thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
