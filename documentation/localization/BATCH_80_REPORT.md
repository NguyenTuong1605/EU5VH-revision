# Lô 80: điều khiển cảnh báo và bộ lọc

**Status:** Đã dịch 4 nhãn trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `DECISION_HIDE_FROM_ALERT`
- `DECISION_UNHIDE_FROM_ALERT`
- `TOGGLE_FILTER_EXCLUDE`
- `SELECT_FILTER`

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.441 trước / 1.437 sau.
- Exact nonempty source-target matches còn lại toàn bộ: 137.984 trước / 137.980 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 4 giá trị không rỗng; protected-token signatures khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt; `git diff --check` đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt.
- Gate toàn phạm vi thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
