# Lô 87: giao diện khoản vay và trái phiếu

**Status:** Đã dịch 9 nhãn/nội dung UI trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `NO_LOANS_TAKEN`
- `NO_LOANS_GIVEN`
- `REPAY_ALL_LOANS_BT`
- `SELL_BONDS_TITLE`
- `REDEEM_BOND_TITLE`
- `REDEEM_BOND_DESC`
- `sell_bonds_capacity_tt`
- `redeem_bonds_gold_tt`
- `government_bond`

Giữ nguyên thuật ngữ tài chính đã dùng trong corpus (“khoản vay”, “trái phiếu chính phủ”) và token game/giá trị.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.411 trước / 1.402 sau.
- Exact nonempty source-target matches còn lại toàn bộ: 137.954 trước / 137.945 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 9 giá trị không rỗng; placeholder, số tiền, icon và token khái niệm khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt; `git diff --check` đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt.
- Gate toàn phạm vi thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
