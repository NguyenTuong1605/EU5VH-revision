# Lô 33: lên án kẻ khởi xướng dị giáo

**Status:** Đã dịch 7 nhãn/tooltip trong `actions_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `denounce_the_heresiarch`, `denounce_the_heresiarch_desc`
- `concede_to_the_schismatics`, `concede_to_the_schismatics_desc`
- `crisis_of_faith_heresiarch_active_tt`, `crisis_of_faith_heresiarch_not_yet_identified_tt`, `crisis_of_faith_heresiarch_identified_tt`

Giữ nguyên ngưỡng 30%; không thêm token mới, không thay đổi key hay source.

## Kiểm tra lô

- `actions_l_english.yml`: 1.384 key trước / 1.384 sau.
- Exact nonempty English matches trong file: 204 trước / 197 sau; 7 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.323 trước / 138.316 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 7 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 13 protected-token findings chưa duyệt ở các key khác; 0 empty chưa duyệt và 0 key thiếu.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt; không tự phê duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
