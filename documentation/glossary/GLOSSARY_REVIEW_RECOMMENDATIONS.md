# EU5VH — Glossary Review Recommendations (Pass 2)

> **Trạng thái: DRAFT — NOT APPROVED.** Không thuật ngữ nào được phê duyệt bởi tài liệu này.
Khuyến nghị là đầu vào cho Project Owner. Các bản dịch là **Inference**; dẫn chứng chứng minh **nghĩa**, không chứng minh cách chọn từ tiếng Việt. “Chuyển từ Pending sang Draft” cũng chỉ là khuyến nghị, chưa được thực hiện.

## Phán định ban đầu và rà soát độc lập

- **Phán định ban đầu (Pass 2):** 741 dòng trong `annotations.tsv` / CSV (`review_status = REVIEWED`) do **một người khảo sát** thực hiện, gắn với 87 nghĩa trong `senses.tsv`. Đây là phán định sơ bộ; **chưa phải Confirmed TermBinding và chưa phải Approved thuật ngữ**.
- **Rà soát độc lập lần hai:** **chưa thực hiện (0/741 dòng)**; 630 dòng được đánh dấu ưu tiên rà soát độc lập (không đạt đồng thời Direct + Cao). Kết quả độc lập phải ghi ở sổ riêng, không sửa/ghi đè phán định ban đầu; quy trình chi tiết ở mục “Quy trình rà soát độc lập lần hai theo cụm” bên dưới.
- **Approved:** hiện **0 thuật ngữ Approved**. Mô hình phê duyệt theo đơn vị thuật ngữ/nghĩa cụ thể (Concept + locale + dạng từ gắn revision) và không kế thừa cho toàn Lexeme; xem `GLOSSARY_SEMANTIC_MODEL.md`.

## Quyết định cần Project Owner

1. **Commoners:** Bình dân / Thường dân / Thứ dân.
2. **Overlord:** Tông chủ / Chủ quốc / Bá chủ.
3. **Personal Union:** đổi sang “Liên hiệp cá nhân” hay giữ “Liên minh cá nhân”.
4. **Opinion:** đổi sang “Thiện cảm”.
5. **Clergy và Cleric:** “Tăng lữ” cho Estate, “Giáo sĩ” cho Pop.
6. **Proximity:** Độ tiếp cận / Độ gần / Độ liên thông.
7. **Regiment:** chấp nhận “Trung đoàn” hay chọn từ mang tính lịch sử hơn.
8. **Bản Việt hiện có:** xác nhận không dùng làm chuẩn, và có mở đợt rà soát thuật ngữ riêng hay không.
9. **Các quyết định về mô hình đa nghĩa, phân phối CSV, quy trình rà soát độc lập và khoảng trống EU5VH-DATA-001:** xem `GLOSSARY_EVIDENCE_REPORT.md` mục 9.

## Khuyến nghị theo thuật ngữ

### Chính trị và chính quyền

| Thuật ngữ | Khuyến nghị | Đề xuất | Lý do / đánh đổi | Căn cứ |
|---|---|---|---|---|
| Country | Giữ | Quốc gia | Định nghĩa trực tiếp; gồm cả loại không lãnh thổ. | `game_concept_country` (game_concepts) |
| Nation | Liên kết | Quốc gia / Dân tộc theo ngữ cảnh | Liên kết Country; chưa đủ bằng chứng là khái niệm riêng. Pending. | `game_concept_nation` (game_concepts) |
| State | Tách | Nhà nước (bộ máy, thực thể); Tình trạng (nghĩa thường) | Không tạo một bản dịch duy nhất. Pending. | `hook_and_cod_wars.100.desc.e` (events/disasters/hook_and_cod_wars); `game_concept_integration_desc` (game_concepts); `catholic_flavor.3.desc` (events/religion/catholic_flavor); `flavor_pap_holy_league.7.historical_info` (events/DHE/flavor_pap_holy_league) |
| Ruler | Giữ | Người cai trị | Áp dụng cho mọi chính thể. | `game_concept_ruler` (game_concepts) |
| Monarch | Giữ | Quân vương | Không thay bằng “Vua”, vốn dành cho tước hiệu King. | `game_concept_monarch` (game_concepts) |
| Monarchy | Tách | Chế độ quân chủ; Nền quân chủ / Vương triều | Loại chính thể khác thực thể lịch sử. | `monarchy` (government_names); `flavor_hab.69.historical_info` (events/DHE/flavor_hab) |
| King | Điều chỉnh | Vua (thêm mục mới) | Tước hiệu, không phải khái niệm cơ chế. | `flavor_hab.2300.historical_info` (events/DHE/flavor_hab) |

### Ngoại giao

| Thuật ngữ | Khuyến nghị | Đề xuất | Lý do / đánh đổi | Căn cứ |
|---|---|---|---|---|
| Subject | Tách | Quốc gia phụ thuộc (khái niệm); Thần dân; Chủ đề | Giữ đề xuất hiện tại cho nghĩa ngoại giao. Lưu ý: Tusi, Fiefdom mang tính chức vị/tước phong. | `game_concept_subject` (game_concepts); `flavor_tur.145.desc` (events/DHE/flavor_tur); `STATIC_MODIFIER_DESC_printing_boom` (static_modifiers); `flavor_glh.3.desc_direct_appeal_to_khan` (events/DHE/flavor_glh) |
| Vassal | Điều chỉnh | Chư hầu | Chuyển từ Pending sang Draft: đã có định nghĩa Subject Type. | `vassal` (subject_interactions); `flavor_liv.1.desc` (events/DHE/flavor_liv) |
| Tributary | Tách | Nước triều cống; (thuộc) triều cống; Phụ lưu | Chuyển từ Pending sang Draft; cấm dịch là “chư hầu”. | `tributary` (subject_interactions); `subject_income_revolutions_advance_desc` (advances); `central_african_group_desc` (culture_groups) |
| Overlord | Điều chỉnh | Tông chủ (thêm mục mới) | Đối ứng với mọi Subject. Phương án khác: “Chủ quốc” (rõ là quốc gia nhưng ít dùng), “Bá chủ” (lệch sang hegemon). | `game_concept_overlord` (game_concepts) |
| Personal Union | Điều chỉnh | Liên hiệp cá nhân | Đổi từ “Liên minh cá nhân” để tách khỏi Alliance. Vẫn Pending. | `game_concept_personal_union` (game_concepts) |
| Annexation | Giữ | Sáp nhập | “Thôn tính” chỉ cho văn xuôi mang sắc thái cưỡng chiếm. | `game_concept_annexation` (game_concepts); `horde_civil_war.4.desc` (events/disasters/horde_civil_war) |
| Integration | Tách | Hợp nhất (trạng thái Location); Sáp nhập (văn xuôi annex); Hội nhập / Tích hợp (nghĩa thường) | Giữ “Hợp nhất” cho cơ chế. | `game_concept_integration` (game_concepts); `diplomatic_annex.1.desc` (events/diplomacy/diplomacy); `kgs_sahel_sudan_trade` (advances) |

### Địa lý và lãnh thổ

| Thuật ngữ | Khuyến nghị | Đề xuất | Lý do / đánh đổi | Căn cứ |
|---|---|---|---|---|
| Location | Giữ | Địa điểm | Không xen “vị trí”, “khu vực” khi chỉ đơn vị bản đồ. | `game_concept_location` (game_concepts); `flavor_cas.1500.desc` (events/DHE/flavor_cas) |
| Province | Giữ | Tỉnh | Đơn vị bản đồ theo chủ sở hữu. | `game_concept_province` (game_concepts) |
| Area | Giữ | Khu vực | Chỉ dùng từ này cho cấp Area. | `game_concept_area` (game_concepts); `lutheranism_events.10.desc` (events/religion/lutheranism_events) |
| Region | Giữ | Vùng | Cấm “khu vực” cho cấp Region. | `game_concept_region` (game_concepts); `flavor_swe.57.desc` (events/DHE/flavor_swe) |
| Core | Tách | Lãnh thổ cốt lõi; Nòng cốt | Trạng thái lãnh thổ khác nghĩa thường. | `game_concept_core` (game_concepts); `flavor_kni.2002.desc` (events/DHE/flavor_kni) |

### Dân cư và đẳng cấp

| Thuật ngữ | Khuyến nghị | Đề xuất | Lý do / đánh đổi | Căn cứ |
|---|---|---|---|---|
| Pop | Giữ | Nhóm dân cư | Nhãn UI ngắn cần kiểm tra trong game. | `game_concept_pop` (game_concepts) |
| Population | Giữ | Dân số | Tổng lượng Pop. | `game_concept_population` (game_concepts) |
| Pop Type / Social Class | Điều chỉnh | Tầng lớp xã hội (thêm mục mới) | Theo nhãn hiển thị “Social Class”; tách khỏi “Đẳng cấp”. | `game_concept_pop_type` (game_concepts) |
| Estate | Tách | Đẳng cấp; Điền trang | Nghĩa tài sản đất đai có thật trong nguồn. | `game_concept_estate` (game_concepts); `flavor_tre.2.desc` (events/DHE/flavor_tre) |
| Nobility | Giữ | Quý tộc | Thêm quy tắc: khi đối lập với Pop Type dùng “Đẳng cấp Quý tộc”. | `nobles_estate` (estate); `flavor_hab.66.desc` (events/DHE/flavor_hab) |
| Noble | Liên kết | Quý tộc | Liên kết với Nobility nhưng giữ bản ghi riêng. | `nobles` (pops); `flavor_ven.81.desc` (events/DHE/flavor_ven) |
| Clergy | Giữ | Tăng lữ | Đánh đổi: “Tăng lữ” quen trong sử học nhưng gợi Phật giáo; “Giáo sĩ” trung tính nhưng trùng Cleric. | `clergy_estate` (estate); `clergy_desc` (pops) |
| Cleric | Điều chỉnh | Giáo sĩ (thêm mục mới) | Pop Type và cá nhân. | `clergy` (pops); `MODIFIER_TYPE_DESC_invite_foreign_cleric_cost_modifier` (modifier_types) |
| Burghers | Liên kết | Thị dân | Hai bản ghi (Estate, Pop Type) cùng bản dịch. | `burghers_estate` (estate) |
| Commoners | Điều chỉnh | Bình dân | Phương án: “Thường dân” (dễ hiểu là đối lập với quân nhân), “Thứ dân” (cổ). Chờ Project Owner. | `peasants_estate` (estate); `sumo_desc` (advances) |
| Peasants | Giữ | Nông dân | Không dùng cho Estate Commoners. | `peasants` (pops); `flavor_kor.26.historical_info` (events/DHE/flavor_kor) |

### Quân sự

| Thuật ngữ | Khuyến nghị | Đề xuất | Lý do / đánh đổi | Căn cứ |
|---|---|---|---|---|
| Levy | Tách | Quân trưng tập (đơn vị); Trưng tập (hành động); Đánh thuế (tài chính) | Cấm “thuế” cho nghĩa quân sự. | `game_concept_levy` (game_concepts); `flavor_kor.26.historical_info` (events/DHE/flavor_kor) |
| Regiment | Điều chỉnh | Trung đoàn | Đánh đổi: quen thuộc, nhưng là thuật ngữ quân sự hiện đại; phương án “Đội quân” mơ hồ. Pending. | `game_concept_regiment` (game_concepts) |
| Standing Army | Liên kết | Quân thường trực | Liên kết Regular Army; loại trừ Levy. | `game_concept_regular_regiment_desc` (game_concepts) |
| Regular Army | Liên kết | Quân đội chính quy | Cùng lực lượng với Standing Army theo định nghĩa. | `game_concept_regular_army` (game_concepts) |

### Chỉ số và quan hệ

| Thuật ngữ | Khuyến nghị | Đề xuất | Lý do / đánh đổi | Căn cứ |
|---|---|---|---|---|
| Stability | Giữ | Ổn định | Chỉ số riêng. | `game_concept_stability` (game_concepts); `flavor_jap.11.desc` (events/DHE/flavor_jap) |
| Legitimacy | Giữ | Chính danh | Không dùng “hợp pháp” cho chỉ số. | `game_concept_legitimacy` (game_concepts); `byz_porphyrogennetos_court_policy_desc` (laws_and_policies) |
| Prestige | Giữ | Uy tín | Chỉ số đối ngoại. | `game_concept_prestige` (game_concepts); `flavor_ven.58.desc` (events/DHE/flavor_ven) |
| Opinion | Tách | Thiện cảm (điểm quan hệ); Ý kiến / Quan điểm | Điểm số đo thích/ghét, không đo “ý kiến”. | `game_concept_opinion` (game_concepts); `rus_intellectual_movements_decision.desc` (decisions/flavor_decisions_rus) |
| Trust | Điều chỉnh | Tin cậy (thêm mục mới) | Không gộp với Opinion. | `game_concept_trust` (game_concepts); `flavor_kor.12.b.entry` (events/DHE/flavor_kor) |

### Quyền lực và quản trị

| Thuật ngữ | Khuyến nghị | Đề xuất | Lý do / đánh đổi | Căn cứ |
|---|---|---|---|---|
| Authority | Tách | Quyền uy (chỉ số); Chính quyền; Thẩm quyền | Pending: mẫu rà soát nhỏ. | `game_concept_papal_authority_desc` (game_concepts); `rise_of_the_szlachta.8.desc` (events/disasters/disaster_rise_of_the_szlachta); `dop_office_of_the_eristavi_desc` (laws_and_policies) |
| Power | Tách | Quyền lực; Sức mạnh; Cường quốc | Cấm “nguồn điện”. Pending cho các chỉ số ghép. | `game_concept_estate_power_desc` (game_concepts); `game_concept_great_power_desc` (game_concepts); `bucentaur_desc` (artists); `flavor_rus.9.desc` (events/DHE/flavor_rus) |
| Control | Tách | Độ kiểm soát (chỉ số); Kiểm soát / Chiếm giữ | Owner khác controller. | `game_concept_control` (game_concepts); `game_concept_location_desc` (game_concepts); `institution_events.153.a` (events/institution_events) |
| Proximity | Giữ Pending | Độ tiếp cận | Phương án: “Độ gần” (sát tiếng Anh, khó hiểu như chỉ số), “Độ liên thông” (gợi mạng lưới, trùng Connectivity). | `game_concept_proximity` (game_concepts); `trading_links_desc` (advances) |

### Tôn giáo và kinh tế

| Thuật ngữ | Khuyến nghị | Đề xuất | Lý do / đánh đổi | Căn cứ |
|---|---|---|---|---|
| Religion | Giữ | Tôn giáo | Khái niệm cơ chế. | `game_concept_religion` (game_concepts) |
| Faith | Liên kết | Đức tin (văn xuôi); Tín ngưỡng / Tôn giáo (chỉ một tôn giáo) | Liên kết Religion; Pending. | `western_schism.1300.a.tt` (events/situations/western_schism_events); `fortified_towns_desc` (advances) |
| Industry | Tách | Ngành sản xuất (cơ chế); Ngành / Nghề; Sự cần mẫn | Pending; tránh “công nghiệp” cho bối cảnh tiền công nghiệp. | `game_concept_industry_promotion_desc` (industry_types); `ara_zaragoza_industry` (advances); `iberian_culture.9.desc` (events/culture/culture_iberian_events) |

## Quy trình rà soát độc lập lần hai theo cụm

### Nguyên tắc

1. **Độc lập với phán định ban đầu:** người rà soát lần hai không phải người đã tạo `annotations.tsv`/`senses.tsv`; trước khi ghi kết quả độc lập không được xem `sense_id`, `evidence_type`, `confidence` của phán định ban đầu (chỉ xem key, văn bản nguồn, ngữ cảnh, `match_types`, domain).
2. **Không ghi đè lịch sử:** không sửa `senses.tsv`, `annotations.tsv`, CSV hoặc bất kỳ phán định ban đầu nào. Kết quả rà soát độc lập ghi ở sổ riêng (đề xuất `scripts/glossary/independent_reviews.tsv`, **chưa tạo** vì chưa có kết quả), giữ cả phán định ban đầu và kết quả độc lập để đối chiếu.
3. **Bằng chứng trước, phán định sau:** mỗi kết quả phải dẫn key nguồn/trích đoạn/ngữ cảnh; không suy từ mặt chữ hoặc từ bản dịch hiện có. Nếu thiếu bằng chứng, ghi `Defer` thay vì đoán.
4. **Rà soát độc lập không phải phê duyệt thuật ngữ:** kể cả khi Confirm, chỉ có thể đề xuất Confirmed TermBinding cho sense đó; Approved thuật ngữ vẫn cần quyết định riêng theo từng term/sense và Project Owner. Không tự đổi trạng thái Foundation (vẫn Draft/Pending, 0 Approved).
5. **Khóa phiên bản:** mọi rà soát gắn commit nguồn `f00d85d3c54c3f138d0034020319c7b53dc58815`, SHA-256 CSV `7454575ac7f5227f950ce287a11211949927bb1c216589278f1f388c07c8771f`, phiên bản `senses.tsv`/`annotations.tsv` và ngày/người thực hiện; không trộn kết quả giữa các revision.
6. **Tách bạch “phán định ban đầu” và “kết quả rà soát độc lập”:** báo cáo của từng cụm phải có hai phần riêng: (a) phán định ban đầu (hiện có, giữ nguyên); (b) kết quả rà soát độc lập (hiện trống). Không thay số liệu ban đầu bằng số liệu sau rà soát.

### Bảng phân biệt

| Tiêu chí | Phán định ban đầu (Pass 2) | Rà soát độc lập lần hai |
|---|---|---|
| Người thực hiện | Một người khảo sát (chưa ghi danh trong artifact) | Người thứ hai độc lập, không phải tác giả phán định ban đầu |
| Đầu vào | Entry nguồn + ngữ cảnh + `senses.tsv`; mẫu chọn có chủ đích | Cùng commit nguồn + key/giá trị nguồn + `senses.tsv`; không xem sense/confidence ban đầu trước khi ghi kết quả |
| Nơi ghi | `scripts/glossary/annotations.tsv`, CSV `review_status = REVIEWED` | Sổ riêng `scripts/glossary/independent_reviews.tsv` (đề xuất, chưa tạo); không sửa file ban đầu |
| Trường kết quả | `sense_id`, `evidence_type`, `confidence`, `note` | `independent_sense_id`, `independent_evidence_type`, `independent_confidence`, `outcome` (Confirm/Request Changes/Reject/Defer), `rationale`, `evidence_keys`, người rà soát, ngày |
| Trạng thái hiện tại | 741 dòng / 87 nghĩa; một người; chưa độc lập | **0 dòng**; chưa thực hiện |
| Hiệu lực | Phán định sơ bộ, không phải Confirmed/Approved | Đề xuất xác nhận/phản biện độc lập; đồng thuận → có thể đề xuất Confirmed TermBinding; bất đồng → Project Owner; không tự Approved |

### Phạm vi và ưu tiên

Tổng dòng đã rà soát ban đầu: 741. Ưu tiên theo 3 mức (không phải mẫu xác suất):

- **P1 — Tin cậy Trung bình:** 352 dòng (gồm Contextual và Structural; xem phân bố từng thuật ngữ ở báo cáo mục 2). Rà soát độc lập trước tiên.
- **P2 — Tin cậy Cao nhưng bằng chứng không phải Direct:** 278 dòng (Contextual/Structural). Rà soát ngay sau P1 vì chưa có văn bản định nghĩa trực tiếp.
- **P3 — Direct + Cao:** 111 dòng. Vẫn thuộc mẫu rà soát theo cụm để kiểm tra tính nhất quán; không miễn kiểm tra.
- **Ngoài 741 dòng đã rà soát:** còn 39.698 dòng `INDEX_ONLY` chưa đọc ngữ nghĩa. Nếu muốn mở rộng rà soát độc lập ra các dòng này, phải định nghĩa trước phương pháp chọn mẫu xác suất/phân tầng (khung mẫu, đơn vị, cỡ mẫu, seed, trọng số, sai số) hoặc rà soát toàn bộ; nếu chỉ chọn thuận tiện thì kết quả chỉ mô tả các dòng đã chọn, **không** kết luận thống kê cho toàn bộ nguồn.

### Các bước thực hiện

1. **Chuẩn bị (khóa đầu vào):** xác nhận commit nguồn, SHA-256 CSV, danh sách key theo cụm; tách danh sách ban đầu và che các cột phán định (`sense_id`, `evidence_type`, `confidence`) khỏi bản gửi người rà soát độc lập.
2. **Đọc độc lập:** người rà soát đọc entry nguồn (và ngữ cảnh tệp/nhóm key khi cần), tự xác định nghĩa theo `senses.tsv` hoặc đề xuất sense mới (`NEW:<slug>`), hoặc ghi `không phải thuật ngữ` (nghĩa thông thường/tên riêng), hoặc `Defer` (thiếu bằng chứng).
3. **Ghi kết quả độc lập trước khi đối chiếu:** ghi `independent_sense_id`, `independent_evidence_type`, `independent_confidence`, `outcome`, lý do, key/trích đoạn bằng chứng vào sổ riêng.
4. **Mở niêm phong và đối chiếu:** so sánh với phán định ban đầu; ghi `agreement` (agree/disagree/unresolved) và bảo toàn cả hai kết quả. Không sửa phán định ban đầu.
5. **Xử lý bất đồng:** thảo luận dựa trên bằng chứng; nếu vẫn bất đồng, ghi `unresolved`/`Defer` và chuyển Project Owner. Mọi thay đổi đề xuất phải ghi rõ lý do, không tự áp dụng vào `senses.tsv`/`annotations.tsv`.
6. **Tổng hợp và báo cáo:** cập nhật bảng riêng “kết quả rà soát độc lập” theo cụm (số Confirm/Request Changes/Reject/Defer, tỷ lệ đồng thuận mô tả trên các dòng đã rà soát, số unresolved); giữ nguyên phần phán định ban đầu. Mọi thay đổi artifact tiếp theo cần thay đổi riêng + ReviewDecision; không tự đổi trạng thái Approved.

### Biểu mẫu ghi kết quả (đề xuất, chưa tạo file)

| Trường | Ý nghĩa |
|---|---|
| `review_round` | Vòng rà soát (ví dụ `pass2-independent-1`) |
| `cluster` | Một trong 7 cụm bên dưới |
| `lexeme` | Nhãn Lexeme tiếng Anh (ví dụ `State`) |
| `independent_reviewer` | Người rà soát độc lập (định danh, không phải tác giả ban đầu) |
| `localization_key` | Key nguồn được rà soát |
| `source_rev` | Commit nguồn cố định `f00d85d3c54c3f138d0034020319c7b53dc58815` |
| `initial_sense_id` | Phán định ban đầu (chép từ `annotations.tsv`, không sửa) |
| `initial_evidence_type` | Direct/Contextual/Structural của phán định ban đầu |
| `initial_confidence` | Cao/Trung bình của phán định ban đầu |
| `independent_sense_id` | Sense độc lập (hoặc `NEW:<slug>`; ghi trước khi đối chiếu) |
| `independent_evidence_type` | Direct/Contextual/Structural/Inference theo bằng chứng độc lập |
| `independent_confidence` | Cao/Trung bình theo đánh giá độc lập |
| `outcome` | `Confirm` / `Request Changes` / `Reject` / `Defer` |
| `agreement` | `agree` / `disagree` / `unresolved` |
| `rationale` | Lý do ngắn gọn, nêu bằng chứng hoặc điểm thiếu |
| `evidence_keys` | Key/trích đoạn nguồn cụ thể |
| `reviewed_at` | Ngày giờ rà soát |

### Tiêu chí hoàn tất một cụm

- Mọi dòng thuộc cụm đã có bản ghi độc lập (tối thiểu toàn bộ P1/P2, và P3 nếu chọn rà soát đầy đủ cụm).
- Mọi bất đồng đã được ghi lý do: hoặc thống nhất bằng bằng chứng, hoặc chuyển Project Owner (`unresolved`/`Defer`).
- Báo cáo cụm có hai phần riêng biệt: phán định ban đầu (không đổi) và kết quả rà soát độc lập; nêu rõ phạm vi đã rà soát và giới hạn suy rộng.
- Không có thuật ngữ nào tự động chuyển Approved; đề xuất thay đổi `senses.tsv`/`annotations.tsv`/schema (nếu có) được ghi thành thay đổi riêng để Project Owner quyết định.

### Thứ tự ưu tiên đề xuất (có thể điều chỉnh)

| Ưu tiên | Cụm | Lý do chính |
|---:|---|---|
| 1 | Annexation / Integration | Chồng lấn nghĩa cao nhất (annex_prose dùng “integration” cho sáp nhập); 22/38 dòng Trung bình; 33/38 cần rà soát độc lập |
| 2 | Subject / Vassal / Tributary / Overlord | 70 dòng ban đầu, 58 cần rà soát độc lập, 10 nghĩa; bản Việt hiện có lẫn “chư hầu/chủ thể/thần dân” |
| 3 | Estate / Commoners / Peasants / Pop Type | 77 dòng, 49 Trung bình, 66 cần rà soát độc lập; đang chờ quyết định từ cho Commoners; Estate vs Pop Type dễ lẫn |
| 4 | Control / Proximity | 53 dòng, 32 Trung bình, 47 cần rà soát độc lập; phân biệt chỉ số Control / controller / Proximity / Connectivity |
| 5 | Country / State / Nation | Khối lượng Tầng 1 lớn nhất (9.049 dòng) nhưng bao phủ chỉ 0,44%; State có 4 nghĩa, 25/25 dòng Contextual, 19 Trung bình |
| 6 | Opinion / Trust | 39 dòng, 33 cần rà soát độc lập; Opinion có 25/25 tin cậy Cao nhưng 22/25 chỉ Contextual; dễ gộp “ý kiến/thiện cảm/tin cậy” |
| 7 | Levy / Regiment / Standing Army | 39 dòng, 30/39 chỉ Contextual/Structural; dễ lẫn Levy quân sự với “thuế”, Regiment với Levy/Standing Army |

### Chi tiết 7 cụm rà soát

Mỗi cụm dưới đây ghi **phán định ban đầu** (giữ nguyên) và trạng thái **rà soát độc lập** (hiện 0/… — chưa thực hiện). Người rà soát độc lập phải trả lời các câu hỏi trọng tâm và kiểm tra bằng chứng được nêu; nếu phát hiện sense mới phải đề xuất bổ sung thay vì gán ép vào sense cũ.

#### Cụm 1 — Subject / Vassal / Tributary / Overlord

**Phán định ban đầu:** 2.403 dòng Tầng 1 · 70 đã rà soát (2.91%) · 10 nghĩa · Tin cậy Cao 55 / Trung bình 15 · Bằng chứng D 12 / C 58 / S 0 · **Cần rà soát độc lập 58 dòng**. **Đã rà soát độc lập: 0 dòng (chưa thực hiện).**

| Thuật ngữ | Nghĩa (`sense_id`) | Khái niệm (rút gọn) | Đề xuất (Draft) | Dòng T2 | Tin cậy (Cao/TB) | Bằng chứng (D/C/S) | Cần rà soát độc lập |
|---|---|---|---|---:|---|---|---:|
| Subject | `dependency` | Country lệ thuộc một Overlord; quy tắc tùy Subject Type | Quốc gia phụ thuộc | 17 | 17/0 | 6/11/0 | 11 |
| Subject | `people` | Thần dân của một người cai trị | Thần dân | 4 | 0/4 | 0/4/0 | 4 |
| Subject | `topic` | Chủ đề, đối tượng được bàn tới | Chủ đề / Đề tài | 2 | 2/0 | 0/2/0 | 2 |
| Subject | `liable` | 'subject to': phải chịu, tùy thuộc | Phải chịu / Tùy thuộc | 1 | 1/0 | 0/1/0 | 1 |
| Vassal | `subject_type` | Loại Subject phổ biến nhất: quản lãnh thổ thay Overlord, nộp phí, theo chiến tranh | Chư hầu | 15 | 15/0 | 2/13/0 | 13 |
| Vassal | `feudal_prose` | Chư thần/lãnh chúa phụ thuộc theo nghĩa lịch sử | Chư hầu / Lãnh chúa phụ thuộc | 7 | 0/7 | 0/7/0 | 7 |
| Tributary | `subject_type` | Loại Subject phải nộp cống định kỳ, giữ nhiều quyền tự chủ hơn Vassal | Nước triều cống | 10 | 10/0 | 2/8/0 | 8 |
| Tributary | `cống_attr` | Tính từ: thuộc việc triều cống | (thuộc) triều cống | 4 | 0/4 | 0/4/0 | 4 |
| Tributary | `river` | Phụ lưu của sông | Phụ lưu | 1 | 1/0 | 0/1/0 | 1 |
| Overlord | `superior` | Country có một hay nhiều Subject; có thể lồng nhiều tầng | Tông chủ (Nước tông chủ) | 9 | 9/0 | 2/7/0 | 7 |

**Câu hỏi trọng tâm cho người rà soát độc lập:**

- Subject (nghĩa phụ thuộc) có phải khái niệm bao trùm mọi Country lệ thuộc một Overlord không? Ba nghĩa people/topic/liable có bị loại khỏi phạm vi thuật ngữ không?
- Vassal và Tributary có phải hai Subject Type riêng biệt? Tributary có bị dịch nhầm thành “chư hầu” không? Nghĩa “phụ lưu” của Tributary có bị lẫn không?
- Overlord có đối ứng với mọi Subject (không riêng Vassal) không? Có bỏ sót từ đồng nghĩa như liege/suzerain không?
- Các Subject Type khác (March, Dominion, Fiefdom, Appanage, Colonial Nation, Tusi…) có bị bỏ khỏi Tầng 1 không?

**Bằng chứng cần kiểm tra:** Đối chiếu `game_concept_subject`, `game_concept_subject_desc`, `vassal_desc`, `tributary_desc`, `game_concept_overlord_desc` và các key trong `subject_interactions_l_english.yml`; kiểm tra trực tiếp cả entry ngoài tập đã rà soát nếu mở rộng mẫu.

**Kết quả rà soát độc lập:** chưa thực hiện (0/70 dòng); ghi vào sổ riêng theo biểu mẫu ở trên, đối chiếu với phán định ban đầu nhưng không ghi đè.

#### Cụm 2 — Country / State / Nation

**Phán định ban đầu:** 9.049 dòng Tầng 1 · 40 đã rà soát (0.44%) · 6 nghĩa · Tin cậy Cao 13 / Trung bình 27 · Bằng chứng D 2 / C 38 / S 0 · **Cần rà soát độc lập 38 dòng**. **Đã rà soát độc lập: 0 dòng (chưa thực hiện).**

| Thuật ngữ | Nghĩa (`sense_id`) | Khái niệm (rút gọn) | Đề xuất (Draft) | Dòng T2 | Tin cậy (Cao/TB) | Bằng chứng (D/C/S) | Cần rà soát độc lập |
|---|---|---|---|---:|---|---|---:|
| Country | `polity` | Thực thể chính trị tham gia ngoại giao, có chính phủ, văn hóa và tôn giáo chính | Quốc gia | 7 | 7/0 | 2/5/0 | 5 |
| State | `polity` | Thực thể nhà nước / quốc gia nói chung | Nhà nước / Quốc gia | 9 | 0/9 | 0/9/0 | 9 |
| State | `apparatus` | Bộ máy quyền lực / chính quyền trung ương | Nhà nước | 10 | 0/10 | 0/10/0 | 10 |
| State | `condition` | Trạng thái, tình trạng | Tình trạng / Trạng thái | 2 | 2/0 | 0/2/0 | 2 |
| State | `compound` | Thành phần của từ ghép (city-state, state religion, imperial states) | Theo từ ghép (thành bang, quốc giáo...) | 4 | 4/0 | 0/4/0 | 4 |
| Nation | `polity_prose` | Cách gọi văn xuôi cho quốc gia/dân tộc | Quốc gia (hoặc Dân tộc theo ngữ cảnh) | 8 | 0/8 | 0/8/0 | 8 |

**Câu hỏi trọng tâm cho người rà soát độc lập:**

- Country có gồm cả thực thể không lãnh thổ/không định cư (army based, society of pops…) không? Có bị dùng lẫn với State không?
- State có đúng 4 nghĩa polity/apparatus/condition/compound không? “Nhà nước” cho apparatus và polity có cần tách ngữ cảnh không? condition và compound có bị coi là thuật ngữ chính trị không?
- Nation có phải chỉ là cách gọi văn xuôi cho Country/dân tộc (không có mô tả concept riêng) không? “Dân tộc” xuất hiện trong ngữ cảnh nào?
- Bao phủ Tầng 2 của Country/State/Nation rất thấp (0,12%–1,21%); không được suy rộng kết luận nghĩa từ số dòng đã đọc.

**Bằng chứng cần kiểm tra:** Đối chiếu `game_concept_country`, `game_concept_country_desc`, `game_concept_nation`, `game_concept_integration_desc` và các entry State đã rà soát (apparatus/polity/condition/compound) trong các tệp sự kiện, luật, chính phủ; kiểm tra thêm key ngoài mẫu nếu có kế hoạch chọn mẫu.

**Kết quả rà soát độc lập:** chưa thực hiện (0/40 dòng); ghi vào sổ riêng theo biểu mẫu ở trên, đối chiếu với phán định ban đầu nhưng không ghi đè.

#### Cụm 3 — Estate / Commoners / Peasants / Pop Type

**Phán định ban đầu:** 2.054 dòng Tầng 1 · 77 đã rà soát (3.75%) · 7 nghĩa · Tin cậy Cao 28 / Trung bình 49 · Bằng chứng D 11 / C 59 / S 7 · **Cần rà soát độc lập 66 dòng**. **Đã rà soát độc lập: 0 dòng (chưa thực hiện).**

| Thuật ngữ | Nghĩa (`sense_id`) | Khái niệm (rút gọn) | Đề xuất (Draft) | Dòng T2 | Tin cậy (Cao/TB) | Bằng chứng (D/C/S) | Cần rà soát độc lập |
|---|---|---|---|---:|---|---|---:|
| Estate | `interest_group` | Nhóm lợi ích đặc biệt có quyền lực chính trị, mức hài lòng và đặc quyền | Đẳng cấp | 14 | 14/0 | 4/10/0 | 10 |
| Estate | `property` | Điền trang, tài sản đất đai | Điền trang | 3 | 3/0 | 0/3/0 | 3 |
| Commoners | `estate` | Tên hiển thị của Estate tầng đáy xã hội (key nội bộ peasants_estate) | Bình dân | 9 | 2/7 | 2/0/7 | 7 |
| Commoners | `social_prose` | Thường dân, người không thuộc quý tộc | Thường dân / Dân thường | 23 | 0/23 | 0/23/0 | 23 |
| Peasants | `pop_type` | Pop Type dân thường, phần lớn làm nông tự cấp | Nông dân | 9 | 3/6 | 3/6/0 | 6 |
| Peasants | `social_prose` | Nông dân theo nghĩa lịch sử | Nông dân | 13 | 0/13 | 0/13/0 | 13 |
| Pop Type / Social Class | `pop_type` | Phân loại xã hội của Pop (hiển thị: 'Social Class') | Tầng lớp xã hội | 6 | 6/0 | 2/4/0 | 4 |

**Câu hỏi trọng tâm cho người rà soát độc lập:**

- Estate (interest_group) khác Estate (property — điền trang/tài sản đất đai) như thế nào? Có dòng nào bị xếp nhầm nghĩa không?
- Commoners có đúng là nhãn hiển thị của Estate `peasants_estate` không? Khác gì với social_prose “thường dân” và với Pop Type Peasants?
- Peasants là Pop Type và/hoặc văn xuôi lịch sử; có bị dùng thay cho Estate Commoners không?
- Pop Type / Social Class (nhãn hiển thị “Social Class”) có bị gộp với Estate không? Có liên quan gì tới Nobility/Noble, Clergy/Cleric, Burghers?
- Lựa chọn tiếng Việt cho Commoners (Bình dân/Thường dân/Thứ dân) và cách tách Estate/Pop Type vẫn chờ Project Owner; rà soát độc lập chỉ kiểm tra nghĩa, không tự quyết định từ.

**Bằng chứng cần kiểm tra:** Đối chiếu `peasants_estate`, `peasants_estate_desc`, `peasants`, `game_concept_estate`, `game_concept_pop_type`, `game_concept_pop`, `game_concept_population`; kiểm tra hàm hiển thị Estate/PopType và các key commoners/peasants; lưu ý 30/32 dòng Commoners có tin cậy Trung bình.

**Kết quả rà soát độc lập:** chưa thực hiện (0/77 dòng); ghi vào sổ riêng theo biểu mẫu ở trên, đối chiếu với phán định ban đầu nhưng không ghi đè.

#### Cụm 4 — Levy / Regiment / Standing Army

**Phán định ban đầu:** 1.169 dòng Tầng 1 · 39 đã rà soát (3.34%) · 4 nghĩa · Tin cậy Cao 39 / Trung bình 0 · Bằng chứng D 9 / C 30 / S 0 · **Cần rà soát độc lập 30 dòng**. **Đã rà soát độc lập: 0 dòng (chưa thực hiện).**

| Thuật ngữ | Nghĩa (`sense_id`) | Khái niệm (rút gọn) | Đề xuất (Draft) | Dòng T2 | Tin cậy (Cao/TB) | Bằng chứng (D/C/S) | Cần rà soát độc lập |
|---|---|---|---|---:|---|---|---:|
| Levy | `unit` | Đơn vị quân do Pop cung cấp khi được gọi (Army/Naval Levy) | Quân trưng tập | 16 | 16/0 | 5/11/0 | 11 |
| Levy | `tax_prose` | Đánh thuế / thu (động từ 'levy') | Đánh thuế / Thu | 1 | 1/0 | 0/1/0 | 1 |
| Regiment | `unit` | Đơn vị cấu thành Army; thuộc levy, mercenary hoặc regular | Trung đoàn | 12 | 12/0 | 2/10/0 | 10 |
| Standing Army | `permanent_force` | Lực lượng thường trực do Regular Regiment hợp thành | Quân thường trực | 10 | 10/0 | 2/8/0 | 8 |

**Câu hỏi trọng tâm cho người rà soát độc lập:**

- Levy (unit) là đơn vị quân do Pop cung cấp khi gọi không? Nghĩa tài chính tax_prose (“đánh thuế/thu”) có bị gộp nhầm không?
- Regiment là đơn vị cấu thành Army gồm levy/mercenary/regular; có đồng nhất với Levy hoặc với Standing Army không?
- Standing Army có phải lực lượng thường trực do Regular Regiment hợp thành, đối lập Levy không? Không có concept riêng; liên kết Regular Army thế nào?
- Cách dịch “raise levies” (trưng tập quân) và việc cấm “thuế” cho nghĩa quân sự Levy có nhất quán không? Có cần kiểm tra thêm Mercenary không?

**Bằng chứng cần kiểm tra:** Đối chiếu `game_concept_levy`, `game_concept_regiment`, `game_concept_regular_regiment_desc`, `game_concept_regular_army` và các entry raise levies/tax prose; lưu ý 30/39 dòng cluster chỉ có bằng chứng Contextual/Structural dù tin cậy Cao.

**Kết quả rà soát độc lập:** chưa thực hiện (0/39 dòng); ghi vào sổ riêng theo biểu mẫu ở trên, đối chiếu với phán định ban đầu nhưng không ghi đè.

#### Cụm 5 — Control / Proximity

**Phán định ban đầu:** 1.643 dòng Tầng 1 · 53 đã rà soát (3.23%) · 5 nghĩa · Tin cậy Cao 21 / Trung bình 32 · Bằng chứng D 6 / C 42 / S 5 · **Cần rà soát độc lập 47 dòng**. **Đã rà soát độc lập: 0 dòng (chưa thực hiện).**

| Thuật ngữ | Nghĩa (`sense_id`) | Khái niệm (rút gọn) | Đề xuất (Draft) | Dòng T2 | Tin cậy (Cao/TB) | Bằng chứng (D/C/S) | Cần rà soát độc lập |
|---|---|---|---|---:|---|---|---:|
| Control | `location_value` | Mức kiểm soát của chủ sở hữu trên Location (tối đa phụ thuộc Proximity) | Độ kiểm soát | 4 | 4/0 | 4/0/0 | 0 |
| Control | `controller` | Ai đang nắm/chiếm giữ một nơi (controller) | Kiểm soát / Chiếm giữ | 5 | 5/0 | 0/0/5 | 5 |
| Control | `general` | Kiểm soát, chi phối, điều hành nói chung | Kiểm soát / Chi phối | 21 | 0/21 | 0/21/0 | 21 |
| Proximity | `mechanic` | Độ gần về hành chính tới thủ đô; suy giảm theo địa hình/hạ tầng; quyết định Control tối đa | Độ tiếp cận | 12 | 12/0 | 2/10/0 | 10 |
| Proximity | `general` | Sự gần gũi (địa lý/quan hệ) | Sự gần gũi / Kề cận | 11 | 0/11 | 0/11/0 | 11 |

**Câu hỏi trọng tâm cho người rà soát độc lập:**

- Control có 3 nghĩa: location_value (chỉ số kiểm soát của owner, tối đa phụ thuộc Proximity), controller (ai chiếm giữ) và general (văn xuôi/động từ) không?
- Proximity có 2 nghĩa: mechanic (độ gần hành chính tới thủ đô, đầu vào của Control tối đa) và general (sự gần gũi) không?
- Owner và controller của một Location có bị nhầm khi dịch Control/controlled không?
- Cách dịch “Độ kiểm soát”, “Độ tiếp cận”, “Độ gần”, “Độ liên thông” cần tách khỏi Connectivity; các dòng Trung bình (32/53) cần kiểm tra ngữ cảnh kỹ.

**Bằng chứng cần kiểm tra:** Đối chiếu `game_concept_control`, `game_concept_location_desc`, `game_concept_proximity`, `trading_links_desc` và các entry về location owner/controller; kiểm tra thêm khái niệm Connectivity nếu xuất hiện.

**Kết quả rà soát độc lập:** chưa thực hiện (0/53 dòng); ghi vào sổ riêng theo biểu mẫu ở trên, đối chiếu với phán định ban đầu nhưng không ghi đè.

#### Cụm 6 — Opinion / Trust

**Phán định ban đầu:** 1.033 dòng Tầng 1 · 39 đã rà soát (3.78%) · 4 nghĩa · Tin cậy Cao 30 / Trung bình 9 · Bằng chứng D 6 / C 33 / S 0 · **Cần rà soát độc lập 33 dòng**. **Đã rà soát độc lập: 0 dòng (chưa thực hiện).**

| Thuật ngữ | Nghĩa (`sense_id`) | Khái niệm (rút gọn) | Đề xuất (Draft) | Dòng T2 | Tin cậy (Cao/TB) | Bằng chứng (D/C/S) | Cần rà soát độc lập |
|---|---|---|---|---:|---|---|---:|
| Opinion | `relation_score` | Mức một Country (hoặc nhóm) thích/ghét đối tượng khác | Thiện cảm | 21 | 21/0 | 3/18/0 | 18 |
| Opinion | `viewpoint` | Ý kiến, quan điểm của người | Ý kiến / Quan điểm | 4 | 4/0 | 0/4/0 | 4 |
| Trust | `relation_score` | Khả năng tin rằng bên kia sẽ hành xử trung thực | Tin cậy | 5 | 5/0 | 3/2/0 | 2 |
| Trust | `general` | Lòng tin / đáng tin nói chung | Lòng tin / Tin cẩn | 9 | 0/9 | 0/9/0 | 9 |

**Câu hỏi trọng tâm cho người rà soát độc lập:**

- Opinion có 2 nghĩa: relation_score (mức thích/ghét trong quan hệ) và viewpoint (ý kiến/quan điểm của người) không? Có dòng nào bị xếp nhầm không?
- Trust có 2 nghĩa: relation_score (kỳ vọng hành xử trung thực) và general (lòng tin/đáng tin) không?
- Hai chỉ số Opinion và Trust có bị gộp hoặc dùng lẫn trong đề xuất tiếng Việt không? “Thiện cảm” và “Tin cậy” có ổn định khi đứng cạnh “ý kiến/quan điểm” không?
- 25/25 dòng Opinion có tin cậy Cao nhưng 22/25 chỉ dựa vào Contextual; cần kiểm tra ngữ cảnh thay vì tin vào nhãn tin cậy.

**Bằng chứng cần kiểm tra:** Đối chiếu `game_concept_opinion`, `game_concept_trust`, `rus_intellectual_movements_decision.desc`, `flavor_kor.12.b.entry` và các entry ngoại giao/estate/decision liên quan.

**Kết quả rà soát độc lập:** chưa thực hiện (0/39 dòng); ghi vào sổ riêng theo biểu mẫu ở trên, đối chiếu với phán định ban đầu nhưng không ghi đè.

#### Cụm 7 — Annexation / Integration

**Phán định ban đầu:** 699 dòng Tầng 1 · 38 đã rà soát (5.44%) · 5 nghĩa · Tin cậy Cao 16 / Trung bình 22 · Bằng chứng D 5 / C 33 / S 0 · **Cần rà soát độc lập 33 dòng**. **Đã rà soát độc lập: 0 dòng (chưa thực hiện).**

| Thuật ngữ | Nghĩa (`sense_id`) | Khái niệm (rút gọn) | Đề xuất (Draft) | Dòng T2 | Tin cậy (Cao/TB) | Bằng chứng (D/C/S) | Cần rà soát độc lập |
|---|---|---|---|---:|---|---|---:|
| Annexation | `absorb_subject` | Overlord tiếp quản hoàn toàn Subject; Subject ngừng tồn tại | Sáp nhập | 13 | 13/0 | 2/11/0 | 11 |
| Annexation | `territorial` | Thôn tính/sáp nhập lãnh thổ hay quốc gia nói chung | Sáp nhập / Thôn tính | 6 | 0/6 | 0/6/0 | 6 |
| Integration | `location_status` | Đưa Location bị chinh phục vào bộ máy quản lý (trạng thái Integrated) | Hợp nhất | 6 | 3/3 | 3/3/0 | 3 |
| Integration | `annex_prose` | Văn xuôi dùng 'integration' để chỉ việc sáp nhập một thực thể | Sáp nhập | 6 | 0/6 | 0/6/0 | 6 |
| Integration | `general` | Hòa nhập/kết hợp theo nghĩa thông thường | Hội nhập / Tích hợp / Kết hợp | 7 | 0/7 | 0/7/0 | 7 |

**Câu hỏi trọng tâm cho người rà soát độc lập:**

- Annexation có 2 nghĩa: absorb_subject (Overlord tiếp quản hoàn toàn Subject; Subject ngừng tồn tại — cấp Country) và territorial (sáp nhập/thôn tính lãnh thổ nói chung) không?
- Integration có 3 nghĩa: location_status (trạng thái Integrated của Location trong thang colonized/conquered/integrated/core), annex_prose (văn xuôi dùng “integration” cho sáp nhập một thực thể) và general (hòa nhập/kết hợp) không?
- Integration annex_prose chồng lấn với Annexation; làm sao gắn TermBinding theo ngữ cảnh để không dịch “integration” thành “hợp nhất” trong câu về sáp nhập chủ thể?
- Phân biệt Sáp nhập (Annexation/absorb_subject), Hợp nhất (Integration/location_status) và Hội nhập/Tích hợp (general); 22/38 dòng Trung bình, 33/38 cần rà soát độc lập.

**Bằng chứng cần kiểm tra:** Đối chiếu `game_concept_annexation`, `game_concept_integration`, `game_concept_integration_desc`, `diplomatic_annex.1.desc`, `game_concept_overlord_desc` và các entry về trạng thái Integration Status của Location; đây là cụm chồng lấn nghĩa cao nhất.

**Kết quả rà soát độc lập:** chưa thực hiện (0/38 dòng); ghi vào sổ riêng theo biểu mẫu ở trên, đối chiếu với phán định ban đầu nhưng không ghi đè.

### Giới hạn thống kê của mẫu rà soát

Mẫu Tầng 2 được chọn có chủ đích để bao phủ định nghĩa/nhãn và mẫu đại diện theo băm key; **không phải mẫu xác suất hay mẫu đại diện thống kê**. Vì vậy:

- Tỷ lệ bao phủ theo từng thuật ngữ chỉ là tỷ lệ dòng Tầng 1 đã đọc ngữ nghĩa, **không** ước lượng độ chính xác hay phân bố nghĩa trong toàn bộ nguồn.
- Số nghĩa đã nhận diện (87) là số sense trong `senses.tsv` đã có ít nhất một dòng rà soát; có thể còn nghĩa chưa thấy. Không được suy “thuật ngữ chỉ có N nghĩa” từ số này.
- Số dòng “cần rà soát độc lập” (630) là tiêu chí ưu tiên dựa trên loại bằng chứng/mức tin cậy, không phải ước lượng tỷ lệ sai sót.
- Nếu muốn kết luận thống kê (ví dụ ước lượng độ chính xác xếp nghĩa của một cụm), phải định nghĩa trước phương pháp chọn mẫu phù hợp (xác suất/phân tầng, khung mẫu, đơn vị lấy mẫu, cỡ mẫu, seed, trọng số, khoảng tin cậy) hoặc rà soát toàn bộ; chọn mẫu thuận tiện chỉ được mô tả cho các dòng đã chọn.

### Liên kết

- Mô hình đa nghĩa & đối chiếu `EU5VH-DATA-001`: `GLOSSARY_SEMANTIC_MODEL.md`.
- Thống kê chuẩn, phân phối CSV và quyết định cần Project Owner: `GLOSSARY_EVIDENCE_REPORT.md`.
