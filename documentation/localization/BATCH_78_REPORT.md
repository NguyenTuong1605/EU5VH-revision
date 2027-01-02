# Lô 78: tiêu đề và tốc độ dòng thời gian chiến dịch

**Status:** Đã dịch 12 nhãn/mô tả trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- Tên chế độ: `mapmode_timeline_ownership_name`, `TOGGLE_TIMELINE_MODE`, `TOGGLE_TIMELINE_MODE_DESC`
- Điều khiển tốc độ: `TIMELINE_SPEED_SELECTOR`, `TIMELINE_REPLAY_SPEED_DESC`
- Tùy chọn tốc độ: `TIMELINE_REPLAY_SPEED_1`, `_5`, `_20`, `_100`, `_200`, `_500`, `_1000`

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.466 trước / 1.454 sau.
- Exact nonempty source-target matches còn lại toàn bộ: 138.009 trước / 137.997 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 12 giá trị không rỗng; token xuống dòng `\\n` và các chữ ký token khác khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt; `git diff --check` đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt.
- Gate toàn phạm vi thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
