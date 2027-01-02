# Lô 74: điều khiển điều hướng dòng thời gian

**Status:** Đã dịch 12 nhãn và mô tả điều khiển trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- Mốc đầu/cuối: `TIMELINE_JUMP_TO_START`, `TIMELINE_JUMP_TO_START_DESC`, `TIMELINE_JUMP_TO_END`, `TIMELINE_JUMP_TO_END_DESC`
- Phát/tạm dừng: `TIMELINE_PLAY`, `TIMELINE_PLAY_DESC`, `TIMELINE_PAUSE`, `TIMELINE_PAUSE_DESC`
- Lùi/tiến một bước: `TIMELINE_STEP_BACKWARD`, `TIMELINE_STEP_BACKWARD_DESC`, `TIMELINE_STEP_FORWARD`, `TIMELINE_STEP_FORWARD_DESC`

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.504 trước / 1.492 sau.
- Exact nonempty source-target matches còn lại toàn bộ: 138.047 trước / 138.035 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 12 giá trị không rỗng; chữ ký token bảo toàn khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt; `git diff --check` đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt.
- Gate toàn phạm vi thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
