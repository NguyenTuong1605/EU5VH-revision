# Lô 73: luật chung và giáo dục trẻ em

**Status:** Đã dịch 3 nhãn UI; reviewer Tuong: pending.

## Phạm vi

- `interfaces_l_english.yml`
  - `CHILD_ED_PROJECTED_GROWTH`
  - `COMMON_LAWS_LAW_CATEGORY`
- `international_organizations_l_english.yml`
  - `UNION_COMMON_LAWS_HEADER`

“Common Laws” được dịch nhất quán là “Luật chung” ở cả hai vị trí. Không thay đổi source, key hay token.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.506 trước / 1.504 sau.
- Exact nonempty source-target matches còn lại toàn bộ: 138.050 trước / 138.047 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt; `git diff --check` đạt.
- Gate toàn phạm vi thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Gate `interfaces_l_english.yml`: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt.
- Gate `international_organizations_l_english.yml`: BLOCKED — 4 empty và 11 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
