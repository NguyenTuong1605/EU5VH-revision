# Lô 82: công thức cuối cùng khi tính quân dịch

**Status:** Đã Việt hóa phần văn bản của 8 công thức trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- Tám key `POP_LEVY_CALC_FINAL_CALCULATION*`, gồm các biến thể theo văn hóa, kiểm soát và khả năng hồi phục.
- Chỉ đổi phần chữ “Final calculation”; toàn bộ biến, dấu định dạng, phép tính và cấu trúc được giữ nguyên.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.433 trước / 1.425 sau.
- Exact nonempty source-target matches còn lại toàn bộ: 137.976 trước / 137.968 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 8 giá trị không rỗng; placeholder/format token multisets khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt; `git diff --check` đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt.
- Gate toàn phạm vi thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
