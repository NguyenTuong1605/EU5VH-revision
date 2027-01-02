# Lô 15: hành động Thập tự chinh và Thánh chiến

**Status:** Đã dịch 12 chuỗi UI/văn bản hành động trong `actions_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

Đã dịch các mục còn nguyên source English:

- `choose_holy_war`, `choose_holy_war_for_recruitment`
- `offer_cardinal_seat_for_crusade`, `preach_the_crusade`
- `preach_the_crusade_zeal_tt`, `hasten_holy_war_preparations_tt`
- `grant_indulgence`, `levy_the_saladin_tithe`, `levy_the_saladin_tithe_tt`
- `offer_recognition_for_jihad`, `issue_a_fatwa`, `issue_a_fatwa_zeal_tt`

Giữ cách dùng đã có trong bản dịch lân cận: “Thập tự chinh”, “thánh chiến”, “ân xá”, “Hồng y” và “nhiệt thành tôn giáo”. Giữ nguyên `[crusade|e]`, `[crusade]`, `[jihad|e]`, `#G 5#!`, `#G 10#!`, `#R 5#!` và `#G 8#!`; không thay đổi key hay source.

## Kiểm tra lô

- `actions_l_english.yml`: 1.384 key trước / 1.384 sau.
- Exact nonempty English matches trong file: 329 trước / 317 sau; 12 mục đã chọn hiện khác source.
- Tổng key: 253.404 trước / 253.404 sau; 0 key thiếu/thừa.
- Exact nonempty source-target matches còn lại toàn bộ: 138.448 trước / 138.436 sau. Đây vẫn là số ứng viên máy móc, chưa được phân loại hết thành văn xuôi cần dịch, tên riêng, placeholder hay giá trị kỹ thuật.
- 12 giá trị đều không rỗng và chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; `test_correction_pass.py`: 53/53; `test_translation_qa_gate.py`: 3/3; `test_missing_key_queue.py`: 2/2.
- Gate riêng file này: BLOCKED — 13 protected-token findings chưa duyệt ở các key khác; 0 empty chưa duyệt và 0 key thiếu.
- Gate trên toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt; không tự phê duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
