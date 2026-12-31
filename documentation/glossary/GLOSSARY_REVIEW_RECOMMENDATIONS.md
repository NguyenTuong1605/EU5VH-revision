# EU5VH — Glossary Review Recommendations (Pass 2)

> **Trạng thái: DRAFT — NOT APPROVED.** Không thuật ngữ nào được phê duyệt bởi tài liệu này.
Khuyến nghị là đầu vào cho Project Owner. Các bản dịch là **Inference**; dẫn chứng chứng minh **nghĩa**, không chứng minh cách chọn từ tiếng Việt. “Chuyển từ Pending sang Draft” cũng chỉ là khuyến nghị, chưa được thực hiện.

## Quyết định cần Project Owner

1. **Commoners:** Bình dân / Thường dân / Thứ dân.
2. **Overlord:** Tông chủ / Chủ quốc / Bá chủ.
3. **Personal Union:** đổi sang “Liên hiệp cá nhân” hay giữ “Liên minh cá nhân”.
4. **Opinion:** đổi sang “Thiện cảm”.
5. **Clergy và Cleric:** “Tăng lữ” cho Estate, “Giáo sĩ” cho Pop.
6. **Proximity:** Độ tiếp cận / Độ gần / Độ liên thông.
7. **Regiment:** chấp nhận “Trung đoàn” hay chọn từ mang tính lịch sử hơn.
8. **Bản Việt hiện có:** xác nhận không dùng làm chuẩn, và có mở đợt rà soát thuật ngữ riêng hay không.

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
