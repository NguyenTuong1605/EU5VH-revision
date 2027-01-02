# Lô 27: hành động Ibadi và Imām

**Status:** Đã dịch 7 nhãn/tooltip trong `actions_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `mobilize_the_shurat_action`, `elect_weak_imam`, `return_to_zuhur_imamate`, `legacy_of_rustamids`
- `mobilize_shurat_cb_tt`, `imam_al_shari_weak_reasoning`, `ibadi_daif_imam_policy_should_be_removed_by`

Giữ nguyên tên riêng Rustamid, thuật ngữ Imām và các token `$shurat$`, `[ShowCasusBelliName('cb_deus_vult')]`, `[casus_belli|e]`, `[country|e]`, cùng các policy/law/action scope. Không thay đổi key hay source.

## Kiểm tra lô

- `actions_l_english.yml`: 1.384 key trước / 1.384 sau.
- Exact nonempty English matches trong file: 241 trước / 234 sau; 7 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.360 trước / 138.353 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 7 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 13 protected-token findings chưa duyệt ở các key khác; 0 empty chưa duyệt và 0 key thiếu.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt; không tự phê duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
