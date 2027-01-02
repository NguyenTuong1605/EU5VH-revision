# Lô 18: giao diện địa điểm hành hương và lựa chọn

**Status:** Đã dịch 7 nhãn/tooltip trong `actions_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `HOLY_SITE_SORT_BY_TRAVEL_MONTHS`, `HOLY_SITE_SORT_BY_GOLD_COST`, `HOLY_SITE_SORT_BY_INFLUENCE_GAIN`
- `join_sect_max_sects_tt`, `choose_target_country`, `join_international_organization_tt`, `choose_war`

Giữ nguyên `[sect|e]`, `[country|e]`, `[opinion|e]`, `[ROOT.GetInternationalOrganization.GetName]` và `[ShowNamedValue('MIN_AVERAGE_OPINION_TO_JOIN_IO')|Y0]`. Không thay đổi key hay source.

## Kiểm tra lô

- `actions_l_english.yml`: 1.384 key trước / 1.384 sau.
- Exact nonempty English matches trong file: 292 trước / 285 sau; 7 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.411 trước / 138.404 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 7 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 13 protected-token findings chưa duyệt ở các key khác; 0 empty chưa duyệt và 0 key thiếu.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt; không tự phê duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
