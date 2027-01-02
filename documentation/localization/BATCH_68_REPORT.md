# Lô 68: nhãn nợ và khoản vay

**Status:** Đã dịch 12 nhãn giao diện tài chính trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `DEBT_BREAKDOWN_BONDS_LABEL`, `_ESTATES_LABEL`, `_FOREIGN_LABEL`
- `LOAN_NAME_government_bond_B`, `_L`
- `LOAN_SHORT_NAME_government_bond_B`, `_L`
- `LOAN_TITLE_government_bond`, `LOAN_TOOLTIP_SZ`
- `LOAN_TYPE_BOND_LABEL`, `_ESTATES_LABEL`, `_FOREIGN_LABEL`

Dùng nhất quán các cách dịch “trái phiếu chính phủ”, “khoản vay từ đẳng cấp” và “khoản vay nước ngoài”; không thay đổi key hay source.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.532 trước / 1.520 sau; 12 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.076 trước / 138.064 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 12 giá trị không rỗng; không có protected-token lệch trong lô.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt trong file; không tự phê duyệt.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
