# Lô 81: nhãn quyền đô thị, thu quân và gợi ý

**Status:** Đã dịch 4 chuỗi UI theo ngữ cảnh trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `TOWN_RIGHTS_CONQUEST_HEADER`
- `POP_LEVY_CALC_MODIFIED_BY`
- `POPS_BY_COUNTRY_OTHER`
- `SV_HINT_NOT_YET_AVAILABLE`

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.437 trước / 1.433 sau.
- Exact nonempty source-target matches còn lại toàn bộ: 137.980 trước / 137.976 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 4 giá trị không rỗng; protected-token signatures khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt; `git diff --check` đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt.
- Gate toàn phạm vi thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
