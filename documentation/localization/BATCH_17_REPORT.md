# Lô 17: chi phí hành động Thập tự chinh và Thánh chiến

**Status:** Đã dịch 14 nhãn/tooltip trong `actions_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- Các nhãn chi phí của ghế Hồng y, công nhận, rao giảng, fatwa, ân xá, tử đạo, cải đạo, chuẩn bị Thánh chiến, Bula de Cruzada, dòng tu quân sự và tình nguyện quân.
- `proclaim_jihad_privileges`, `proclaim_jihad_privileges_price`, `proclaim_jihad_privileges_tt`.

Giữ nguyên tên riêng `Bula de Cruzada` và các token `[member|e]`, `[SCOPE.sInternationalOrganization('recipient').GetName]`, `[ShowModifier('jihad_privileges')]`, `#Y 5#!`. Không thay đổi key hay source.

## Kiểm tra lô

- `actions_l_english.yml`: 1.384 key trước / 1.384 sau.
- Exact nonempty English matches trong file: 306 trước / 292 sau; 14 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.425 trước / 138.411 sau.
- Cả 14 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; `test_correction_pass.py`: 53/53; `test_translation_qa_gate.py`: 3/3; `test_missing_key_queue.py`: 2/2.
- Gate riêng file này: BLOCKED — 13 protected-token findings chưa duyệt ở các key khác; 0 empty chưa duyệt và 0 key thiếu.
- Gate trên toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt; không tự phê duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
