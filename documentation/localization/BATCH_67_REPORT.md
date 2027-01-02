# Lô 67: giao diện nghệ sĩ và hiệp sĩ

**Status:** Đã dịch 4 nhãn trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `HIRE_NEW_ARTIST_BUTTON`
- `CULTURE_LATERAL_VIEW_COURT_OF_ARTS`
- `CHIVALRIC_ORDER_CHARACTER_MODIFIERS_TITLE`
- `CHIVALRIC_ORDER_MEMBERS_TITLE`

Không thay đổi key hay source.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.536 trước / 1.532 sau; 4 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.080 trước / 138.076 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 4 giá trị không rỗng; không có protected-token lệch trong lô.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt trong file; không tự phê duyệt.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
