# Lô 12: âm thanh thông báo trò chuyện chơi mạng

**Status:** Implemented; đã tự rà soát nội dung và token. Reviewer Tuong: pending.

## Phạm vi

Dịch 2 khóa UI trong `settings_l_english.yml`:
- `SETTING_MP_CHAT_SOUND`: “Âm thanh thông báo trò chuyện chơi mạng”.
- `SETTING_MP_CHAT_SOUND_TOOLTIP`: hướng dẫn phát âm thanh khi nhận tin nhắn trò chuyện hoặc tin nhắn riêng lúc cửa sổ trò chuyện đang đóng.

Đã tham chiếu `APPROVED_TERMS.md`. Glossary chưa có mục cho các thuật ngữ UI này; dùng “chơi mạng” và “trò chuyện” theo các mục liền kề trong cùng file. Không thêm thuật ngữ vào glossary đã duyệt.

Giữ nguyên key, `#T`, `$SETTING_MP_CHAT_SOUND$`, `#!` và newline `\n`. Không điền giá trị rỗng/MAP; không sửa `source/`.

## Kiểm tra lô

- Tổng số key trong file: 371 trước / 371 sau; tập key vẫn khớp source.
- Hai giá trị được chọn trùng source trước lô: 2; sau lô: 0.
- Empty trong file: 0; protected-token mismatch trong file: 0.
- Snapshot audit: 584 source / 584 target; 0 file thiếu/thừa, 0 key thiếu/thừa.
- QA gate cho tập file thay đổi: PASS; không có key thiếu, empty chưa duyệt hoặc token mismatch chưa duyệt.
- `test_translation_qa_gate.py`: 3/3 đạt; `test_missing_key_queue.py`: 2/2 đạt.
- Corpus validation: 49 fixture đạt; correction/tool-behavior suite: 53/53 đạt.
- UTF-8 BOM và LF được giữ nguyên. Chưa thử trong game; reviewer chưa duyệt lô.

QA gate PASS chỉ áp dụng cho tập file đã đổi, không phải phê duyệt phát hành. Baseline vẫn còn 1.362 empty và 3.424 protected-token mismatch cần triage/review.
