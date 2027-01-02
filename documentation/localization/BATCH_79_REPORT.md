# Lô 79: giao diện quản lý mod và DLC

**Status:** Đã dịch 13 nhãn/mô tả trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `MODS_GUI_CREATE_PLAYSET_TOOLTIP_TOO_LONG`
- `MODS_GUI_BROWSE_WORKSHOP`
- `MODS_GUI_DLC_TOGGLE_ENABLED_NOT_OWNED`
- `MODS_GUI_CONFIRM_CLOSE_UNSAVED`
- `MODS_GUI_CONFIRM_CLOSE_UNSAVED_DESC`
- `MODS_GUI_CONFIRM_CLOSE_NOT_APPLIED`
- `MODS_GUI_CONFIRM_CLOSE_NOT_APPLIED_DESC`
- `MODS_GUI_CONFIRM_DELETE_PLAYSET`
- `MODS_GUI_CONFIRM_DELETE_PLAYSET_DESC`
- `MODS_GUI_SAVE`
- `MODS_GUI_TAB_MODS`
- `MODS_GUI_SEARCH_PLACEHOLDER`
- `MODS_GUI_CARD_VERSION_LABEL`

Giữ nguyên “Playset”, “Workshop” và “DLC” làm thuật ngữ/tên giao diện; không đưa thuật ngữ mới vào glossary đã duyệt.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.454 trước / 1.441 sau.
- Exact nonempty source-target matches còn lại toàn bộ: 137.997 trước / 137.984 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 13 giá trị không rỗng; protected-token signatures khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt; `git diff --check` đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt.
- Gate toàn phạm vi thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
