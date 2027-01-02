# Lô 14: UI và điều khiển dòng thời gian

**Status:** Đã dịch 27 giá trị còn nguyên English trong `settings_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

Đã dịch các nhãn và hướng dẫn UI về chất lượng biểu tượng, cải cách chính phủ và điều khiển dòng thời gian:

- 11 mục setting/option: `OPTION_VERY_HIGH`, `OPTION_NONE`, `OPTION_SMOOTH`, `OPTION_SHARP`, `SETTING_ICON_SCALING_QUALITY`, `SETTING_ICON_SCALING_QUALITY_TOOLTIP`, `SETTING_GOVERNMENT_REFORMS_EXPANDED_VIEW`, `SETTING_GOVERNMENT_REFORMS_EXPANDED_VIEW_TOOLTIP`, `SETTING_INPUT_CONTEXT_TIMELINE`, `SETTING_INPUT_CONTEXT_TIMELINE_TOOLTIP`, `SETTING_INPUT_ACTION_TIMELINE_TOGGLE_PLAY`.
- 16 mục điều khiển: tốc độ phát lại 1–7; tiến/lùi một bước; tiến/lùi một tháng; tiến/lùi một năm; về đầu/đến cuối dòng thời gian; từ chối.

Giữ nguyên cấu trúc key, `$SETTING_...$`, `#T`, `#H`, `#!` và các newline trong tooltip. Không dịch các biểu thức kỹ thuật, giá trị placeholder hoặc chữ viết tắt chỉ vì chúng trùng source.

## Kiểm tra lô

- `settings_l_english.yml`: 371 key trước / 371 sau.
- 27 giá trị trùng source English trước lô → 0 trong nhóm đã chọn.
- Toàn bộ giá trị không rỗng, khác source và giữ nguyên protected-token theo kiểm tra trực tiếp.
- Tổng key trong phạm vi: 253.404 trước / 253.404 sau; 0 key thiếu/thừa.
- Ứng viên nonempty trùng nguyên văn source trên toàn bộ 584 file: 138.475 → 138.448. Đây là số đối chiếu máy móc, còn chứa tên riêng, thuật ngữ, giá trị kỹ thuật và các mục cần phân loại; không phải 138.448 câu đã xác nhận đều cần dịch.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; `test_correction_pass.py`: 53/53; `test_translation_qa_gate.py`: 3/3; `test_missing_key_queue.py`: 2/2.
- QA gate chỉ riêng `settings_l_english.yml`: PASS — 0 key thiếu, empty chưa duyệt hoặc protected-token finding chưa duyệt.
- Live QA gate trên toàn bộ tập file thay đổi: BLOCKED — 16 empty chưa duyệt và 680 protected-token findings chưa duyệt nằm ở các key khác trong phạm vi file đã thay đổi.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
