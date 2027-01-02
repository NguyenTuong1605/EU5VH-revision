# Lô 84: điều khiển tăng/giảm theo mức

**Status:** Đã dịch 4 nhãn trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `RANGED_ACTION_STEP_INCREASE`
- `RANGED_ACTION_STEP_DECREASE`
- `RANGED_ACTION_MAX_INCREASE`
- `RANGED_ACTION_MAX_DECREASE`

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.423 trước / 1.419 sau.
- Exact nonempty source-target matches còn lại toàn bộ: 137.966 trước / 137.962 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 4 giá trị không rỗng; protected-token signatures khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt; `git diff --check` đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt.
- Gate toàn phạm vi thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
