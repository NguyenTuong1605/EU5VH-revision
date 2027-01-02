# Lô 85: nhãn giao diện cho hứa hôn

**Status:** Đã dịch 5 nhãn trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `MARRIAGE_FINDER_BETROTHAL`
- `MARRIAGE_FINDER_SELECT_TITLE_BETROTHAL`
- `MARRIAGE_FIND_SELECT_COUNTRY_BETROTHAL`
- `MARRIAGE_FIND_SELECT_CHARACTER_BETROTHAL`
- `characters_eligible_for_betrothal`

Dùng thuật ngữ glossary `[betrothal|e]` là “Hứa hôn”; giữ nguyên token quốc gia, nhân vật và khái niệm.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.419 trước / 1.414 sau.
- Exact nonempty source-target matches còn lại toàn bộ: 137.962 trước / 137.957 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 5 giá trị không rỗng; protected-token multisets khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt; `git diff --check` đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt.
- Gate toàn phạm vi thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
