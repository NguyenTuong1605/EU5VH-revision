# Lô 34: thủ phủ tỉnh và tìm nghệ sĩ

**Status:** Đã dịch 4 nhãn/tooltip trong `actions_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `set_province_capital_desc`
- `seek_artist`, `seek_artist_desc`, `seek_artist_select_type`

Giữ nguyên `[location|e]`, `[province_capital|e]` và `[population_growth|e]`. Không thay đổi key hay source.

## Kiểm tra lô

- `actions_l_english.yml`: 1.384 key trước / 1.384 sau.
- Exact nonempty English matches trong file: 197 trước / 193 sau; 4 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.316 trước / 138.312 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 4 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 13 protected-token findings chưa duyệt ở các key khác; 0 empty chưa duyệt và 0 key thiếu.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt; không tự phê duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
