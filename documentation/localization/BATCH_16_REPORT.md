# Lô 16: Zakat, thánh tích và chiến lợi phẩm

**Status:** Đã dịch 11 chuỗi hành động trong `actions_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `promise_of_martyrdom`
- `levy_the_war_zakat`, `levy_the_war_zakat_tt`
- `recover_holy_relics`, `plunder_the_conquered`
- `convert_occupied_territory`, `convert_occupied_territory_crusade_tt`, `convert_occupied_territory_jihad_tt`
- `discipline_the_faithless`
- `distribute_holy_war_spoils`, `distribute_holy_war_spoils_tt`

Giữ nguyên thuật ngữ Zakat, thánh tích, cùng các token `[jihad|e]`, `[jihad]`, `[locations|e]`, `[pops|e]`, `[ShowReligionName('catholic')]`, `#G 30#!` và `#G 5#!`. Không thay đổi key hay source.

## Kiểm tra lô

- `actions_l_english.yml`: 1.384 key trước / 1.384 sau.
- Exact nonempty English matches trong file: 317 trước / 306 sau; 11 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.436 trước / 138.425 sau.
- 11 giá trị đều không rỗng và chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; `test_correction_pass.py`: 53/53; `test_translation_qa_gate.py`: 3/3; `test_missing_key_queue.py`: 2/2.
- Gate riêng file này: BLOCKED — 13 protected-token findings chưa duyệt ở các key khác; 0 empty chưa duyệt và 0 key thiếu.
- Gate trên toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt; không tự phê duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
