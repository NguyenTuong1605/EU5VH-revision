# Lô 13: xử lý 16 key trống cần dịch

**Status:** Đã dịch và sửa cú pháp; reviewer Tuong: pending.

## Phạm vi

Xử lý 16 mục `needs_translation` trong triage:

- `advances_l_english.yml`: `preobrazhensky_semyonovsky_imperial_guard_desc`, `tkd_fuurinkazan_desc`, `wojsko_komputoe_desc`
- `artists_l_english.yml`: `abduction_from_the_seraglio_desc`
- `culture_groups_l_english.yml`: `indian_group_desc`
- `events/DHE/flavor_bul_l_english.yml`: `flavor_bul.4.historical_info`
- `events/DHE/flavor_eng_l_english.yml`: `flavor_eng.31.a`, `flavor_eng.193.historical_info`
- `events/DHE/flavor_tim_l_english.yml`: `flavor_tim.5.entry`, `flavor_tim.1100.entry`
- `events/DHE/flavor_ven_l_english.yml`: `flavor_ven.35.desc`
- `events/diplomacy/subject_interaction_events_l_english.yml`: `subject_interaction_events.24.desc`
- `events/government/theocratic_flavor_l_english.yml`: `theocratic_flavor.7.a`
- `interfaces_l_english.yml`: `MARITIME_SUBTAB_PRIVATEERS_TT_FLAVOR_TEXT`
- `international_organizations_l_english.yml`: `SUBTAB_IO_OVERVIEW_TT_FLAVOR_TEXT`
- `laws_and_policies_l_english.yml`: `valide_sultan_court_policy_desc`

Kiểm tra trước khi sửa cho thấy audit parser đọc cả 16 giá trị là rỗng: 14 dòng có nội dung tiếng Việt nhưng dấu nháy lồng làm parser kết thúc giá trị ngay lập tức; hai dòng thực sự rỗng. Đã biên tập lại và tuần tự hóa an toàn cả 16. Không sửa source English, không điền các key MAP/rỗng khác, không thay đổi tập key.

## Kiểm tra lô

- Key được xử lý: 16; target rỗng theo parser trước/sau: 16 → 0.
- Tổng key trong phạm vi: 253.404 trước / 253.404 sau; 0 key thiếu/thừa.
- Empty toàn bộ target: 1.362 → 1.346.
- Cả 16 giá trị hiện không rỗng, khác source và giữ nguyên chữ ký protected-token.
- Snapshot audit hiện tại: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; `test_correction_pass.py`: 53/53; `test_translation_qa_gate.py`: 3/3; `test_missing_key_queue.py`: 2/2.
- Live QA gate trên toàn bộ tập file thay đổi: BLOCKED — 16 empty chưa duyệt khác và 680 protected-token findings chưa duyệt trong các file đã thay đổi. Không tự phê duyệt các finding này.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.

## Thuật ngữ và phạm vi review

Giữ nguyên tên riêng/tác phẩm như Fazlallah, Sejm, Wojsko Komputowe, Relazioni, Leviathan và Principia; không chuyển chúng thành văn xuôi dịch nghĩa. Không có mục glossary đã duyệt mới cần thêm. Bản dịch chờ reviewer xác nhận ngữ nghĩa và văn phong.
