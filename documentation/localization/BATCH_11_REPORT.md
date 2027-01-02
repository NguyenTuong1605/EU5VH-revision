# Lô 11: tùy chọn bản lưu trong menu tạm dừng

**Status:** Implemented; kiểm tra tĩnh đạt. Reviewer Tuong: pending.

## Phạm vi

Dịch 2 khóa UI trong `pause_menu_l_english.yml`:
- `HIDE_OUTDATED_SAVES_IS_OFF`: “Chỉ hiển thị các bản lưu tương thích”.
- `HIDE_OUTDATED_SAVES_IS_ON`: “Hiển thị tất cả bản lưu”.

Giữ nguyên các key, cấu trúc tooltip, `#T`/`#!` và newline `\n`. Không thay đổi `source/`.

## Kiểm tra lô

- Tổng số key trong file: 24 trước / 24 sau.
- Giá trị văn xuôi còn trùng source: 2 trước / 0 sau.
- Empty trong file: 0 trước / 0 sau; protected-token mismatch: 0 trước / 0 sau.
- Snapshot audit: 584 source / 584 target; 0 file thiếu/thừa, 0 key thiếu/thừa.
- QA gate cho tập file thay đổi: PASS; 0 key thiếu, empty chưa duyệt hoặc token mismatch chưa duyệt.
- QA gate này không phải phê duyệt phát hành. Toàn bộ baseline vẫn còn 1.362 empty và 3.424 protected-token mismatch cần triage/review.
- `test_translation_qa_gate.py`: 3/3 đạt; `test_missing_key_queue.py`: 2/2 đạt; `git diff --check` đạt.
- UTF-8 BOM và LF được giữ nguyên. Chưa thử trong game; reviewer chưa duyệt lô.
