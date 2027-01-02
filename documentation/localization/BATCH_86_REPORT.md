# Lô 86: nhãn trạng thái hứa hôn

**Status:** Đã dịch 3 chuỗi trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `MARRIAGE_FIND_STILL_INFANT`
- `heir_status_icon_marriage`
- `heir_status_icon_betrothal`

Giữ nguyên placeholder nhân vật, tag điều kiện và token khái niệm.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.414 trước / 1.411 sau.
- Exact nonempty source-target matches còn lại toàn bộ: 137.957 trước / 137.954 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 3 giá trị không rỗng; protected-token multisets khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt; `git diff --check` đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt.
- Gate toàn phạm vi thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
