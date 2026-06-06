# Phiếu duyệt chuyên gia — T1.2 (Review, M10 workflow §3.5)

> ⚙️ **File này sinh tự động** bởi `src/review_queue.py` từ `content/*.yaml` — ĐỪNG sửa tay.
> Chuyên gia duyệt trên đây → cập nhật `verified: true` + sửa `citation` trong **YAML nguồn**
> → chạy lại `validate.py` (số verified tăng). T1.2 xong khi **0 mục CẦN KIỂM CHỨNG & 100% verified**.
>
> Ký hiệu cột *Duyệt*: ✅ chấp nhận · ✏️ sửa (ghi nguồn đúng ở *Ghi chú*) · ❌ loại

**Tổng:** 45 node, 79 edge · chưa verified: 45 node / 79 edge · **CẦN KIỂM CHỨNG: 5 node / 2 edge**

## ⚠️ Ưu tiên 1 — các mục CẦN KIỂM CHỨNG

| Đối tượng | Nội dung | Citation hiện tại | Duyệt | Nguồn đúng / Ghi chú | Người duyệt |
|---|---|---|---|---|---|
| `thuong_hai_tang_dien` (Source) | 滄海桑田 | CẦN KIỂM CHỨNG — xác nhận nguồn cổ điển của 滄海桑田. |  |  |  |
| `thanh_tam_tai_nhan` (Author) | Thanh Tâm Tài Nhân | Tác giả Kim Vân Kiều truyện; niên đại cụ thể CẦN KIỂM CHỨNG. |  |  |  |
| `bi_sac_tu_phong` (Allusion) | Bỉ sắc tư phong | Thành ngữ Hán-Việt; tự dạng Hán CẦN KIỂM CHỨNG. |  |  |  |
| `khuynh_quoc_khuynh_thanh` (Source) | 傾國傾城 | Bài ca Lý Diên Niên về Lý phu nhân (chép trong Hán thư) — CẦN KIỂM CHỨNG xuất xứ chính xác. |  |  |  |
| `hang_nga` (Source) | 嫦娥 | Thần thoại Trung Hoa; tích chép trong Hoài Nam Tử (淮南子) — CẦN KIỂM CHỨNG xuất xứ chính xác. |  |  |  |
| `to_nga -ALSO_USED_BY-> ho_xuan_huong` | (edge) | CẦN KIỂM CHỨNG — bài thơ cụ thể của Hồ Xuân Hương dùng điển Tố Nga chưa được xác định. |  |  |  |
| `ho_xuan_huong -CONTRASTS_WITH-> ve_dep_ly_tuong` | (edge) | CẦN KIỂM CHỨNG — giọng mỉa mai của HXH với mô-típ 'mỹ nhân' cần dẫn chứng văn bản. |  |  |  |

## Node — toàn bộ

| ID | Type | Nội dung | Citation | Duyệt | Ghi chú | Người duyệt |
|---|---|---|---|---|---|---|
| 🔴 `verse_0001` | Verse | Trăm năm trong cõi người ta | Truyện Kiều, câu 1 (bản Đào Duy Anh). |  |  |  |
| 🔴 `verse_0002` | Verse | Chữ tài chữ mệnh khéo là ghét nhau | Truyện Kiều, câu 2 (bản Đào Duy Anh). |  |  |  |
| 🔴 `verse_0003` | Verse | Trải qua một cuộc bể dâu | Truyện Kiều, câu 3 (bản Đào Duy Anh). |  |  |  |
| 🔴 `verse_0006` | Verse | Trời xanh quen thói má hồng đánh ghen | Truyện Kiều, câu 6 (bản Đào Duy Anh). |  |  |  |
| 🔴 `verse_0008` | Verse | Phong tình cổ lục còn truyền sử xanh | Truyện Kiều, câu 8 (bản Đào Duy Anh). |  |  |  |
| 🔴 `verse_0011` | Verse | Có nhà viên ngoại họ Vương | Truyện Kiều, câu 11 (bản Đào Duy Anh). |  |  |  |
| 🔴 `verse_0014` | Verse | Vương Quan là chữ, nối dòng nho gia | Truyện Kiều, câu 14 (bản Đào Duy Anh). |  |  |  |
| 🔴 `verse_0016` | Verse | Thúy Kiều là chị em là Thúy Vân | Truyện Kiều, câu 16 (bản Đào Duy Anh). |  |  |  |
| 🔴 `verse_0017` | Verse | Mai cốt cách tuyết tinh thần | Truyện Kiều, câu 17 (bản Đào Duy Anh). |  |  |  |
| 🔴 `verse_0019` | Verse | Vân xem trang trọng khác vời | Truyện Kiều, câu 19 (bản Đào Duy Anh). |  |  |  |
| 🔴 `verse_0020` | Verse | Khuôn trăng đầy đặn nét ngài nở nang | Truyện Kiều, câu 20 (bản Đào Duy Anh). |  |  |  |
| 🔴 `be_dau` | Allusion | Bể dâu | Điển 'bể dâu' rút từ thành ngữ Hán 'thương hải tang điền'. |  |  |  |
| 🔴 `thuong_hai_tang_dien` | Source | 滄海桑田 | CẦN KIỂM CHỨNG — xác nhận nguồn cổ điển của 滄海桑田. |  |  |  |
| 🔴 `kim_van_kieu_truyen` | Work | Kim Vân Kiều truyện | Truyện Kiều phỏng tác từ Kim Vân Kiều truyện (Thanh Tâm Tài Nhân). |  |  |  |
| 🔴 `thanh_tam_tai_nhan` | Author | Thanh Tâm Tài Nhân | Tác giả Kim Vân Kiều truyện; niên đại cụ thể CẦN KIỂM CHỨNG. |  |  |  |
| 🔴 `tai_menh_tuong_do` | Concept | Tài mệnh tương đố | Chủ đề tư tưởng xuyên suốt Truyện Kiều (câu 1–2). |  |  |  |
| 🔴 `hong_nhan_bac_menh` | Concept | Hồng nhan bạc mệnh | Mô-típ phổ biến trong văn học cổ điển; biểu hiện ở câu 6. |  |  |  |
| 🔴 `vo_thuong` | Concept | Vô thường / biến thiên | Phạm trù tư tưởng (curatorial). |  |  |  |
| 🔴 `vuong_vien_ngoai` | Character | Vương viên ngoại | Truyện Kiều, câu 11. |  |  |  |
| 🔴 `vuong_quan` | Character | Vương Quan | Truyện Kiều, câu 14. |  |  |  |
| 🔴 `hong_nhan_bac_menh_theme` | Theme | Hồng nhan bạc mệnh | Cụm chủ đề curatorial. |  |  |  |
| 🔴 `verse_0005` | Verse | Lạ gì bỉ sắc tư phong | Truyện Kiều, câu 5 (bản Đào Duy Anh). |  |  |  |
| 🔴 `verse_0023` | Verse | Kiều càng sắc sảo mặn mà | Truyện Kiều, câu 23 (bản Đào Duy Anh). |  |  |  |
| 🔴 `verse_0025` | Verse | Làn thu thủy nét xuân sơn | Truyện Kiều, câu 25 (bản Đào Duy Anh). |  |  |  |
| 🔴 `verse_0026` | Verse | Hoa ghen thua thắm liễu hờn kém xanh | Truyện Kiều, câu 26 (bản Đào Duy Anh). |  |  |  |
| 🔴 `verse_0027` | Verse | Một hai nghiêng nước nghiêng thành | Truyện Kiều, câu 27 (bản Đào Duy Anh). |  |  |  |
| 🔴 `verse_0028` | Verse | Sắc đành đòi một tài đành họa hai | Truyện Kiều, câu 28 (bản Đào Duy Anh). |  |  |  |
| 🔴 `verse_0029` | Verse | Thông minh vốn sẵn tính trời | Truyện Kiều, câu 29 (bản Đào Duy Anh). |  |  |  |
| 🔴 `verse_0030` | Verse | Pha nghề thi họa đủ mùi ca ngâm | Truyện Kiều, câu 30 (bản Đào Duy Anh). |  |  |  |
| 🔴 `bi_sac_tu_phong` | Allusion | Bỉ sắc tư phong | Thành ngữ Hán-Việt; tự dạng Hán CẦN KIỂM CHỨNG. |  |  |  |
| 🔴 `hong_nhan` | Allusion | Hồng nhan | Điển 'hồng nhan' (紅顏) — kiến thức điển cố phổ thông. |  |  |  |
| 🔴 `thu_thuy` | Allusion | Thu thủy | Hình ảnh ước lệ 秋水 trong văn học cổ điển. |  |  |  |
| 🔴 `xuan_son` | Allusion | Xuân sơn | Hình ảnh ước lệ 春山 trong văn học cổ điển. |  |  |  |
| 🔴 `nghieng_nuoc_nghieng_thanh` | Allusion | Nghiêng nước nghiêng thành | Điển 'khuynh quốc khuynh thành'; xem node nguồn Hán. |  |  |  |
| 🔴 `khuynh_quoc_khuynh_thanh` | Source | 傾國傾城 | Bài ca Lý Diên Niên về Lý phu nhân (chép trong Hán thư) — CẦN KIỂM CHỨNG xuất xứ chính xác. |  |  |  |
| 🔴 `truyen_kieu` | Work | Truyện Kiều | Nguyễn Du, Truyện Kiều (bản chú giải Đào Duy Anh). |  |  |  |
| 🔴 `verse_0015` | Verse | Đầu lòng hai ả tố nga | Truyện Kiều, câu 15 (bản Đào Duy Anh); câu 16: 'Thúy Kiều là chị em là Thúy Vân'. |  |  |  |
| 🔴 `to_nga` | Allusion | Tố Nga | Từ điển điển cố văn học, mục 'Tố Nga' / 'Hằng Nga'. |  |  |  |
| 🔴 `hang_nga` | Source | 嫦娥 | Thần thoại Trung Hoa; tích chép trong Hoài Nam Tử (淮南子) — CẦN KIỂM CHỨNG xuất xứ chính xác. |  |  |  |
| 🔴 `ve_dep_ly_tuong` | Concept | Vẻ đẹp lý tưởng | Phạm trù phân tích (curatorial) — không phải trích dẫn văn bản gốc. |  |  |  |
| 🔴 `nguyen_du` | Author | Nguyễn Du | Tiểu sử Nguyễn Du — kiến thức phổ thông văn học sử. |  |  |  |
| 🔴 `ho_xuan_huong` | Author | Hồ Xuân Hương | Tiểu sử Hồ Xuân Hương — kiến thức phổ thông văn học sử. |  |  |  |
| 🔴 `thuy_kieu` | Character | Thúy Kiều | Truyện Kiều, câu 15–16 (bản Đào Duy Anh). |  |  |  |
| 🔴 `thuy_van` | Character | Thúy Vân | Truyện Kiều, câu 15–16 (bản Đào Duy Anh). |  |  |  |
| 🔴 `my_nhan_tho_nom` | Theme | Mỹ nhân trong thơ Nôm | Cụm chủ đề curatorial — gom nhóm để fog-of-war 'sáng' theo vùng. |  |  |  |

## Edge — toàn bộ

| Edge | Citation | Duyệt | Ghi chú | Người duyệt |
|---|---|---|---|---|
| 🔴 `truyen_kieu -CONTAINS-> verse_0001` | Truyện Kiều, câu 1. |  |  |  |
| 🔴 `truyen_kieu -CONTAINS-> verse_0002` | Truyện Kiều, câu 2. |  |  |  |
| 🔴 `truyen_kieu -CONTAINS-> verse_0003` | Truyện Kiều, câu 3. |  |  |  |
| 🔴 `truyen_kieu -CONTAINS-> verse_0006` | Truyện Kiều, câu 6. |  |  |  |
| 🔴 `truyen_kieu -CONTAINS-> verse_0008` | Truyện Kiều, câu 8. |  |  |  |
| 🔴 `truyen_kieu -CONTAINS-> verse_0011` | Truyện Kiều, câu 11. |  |  |  |
| 🔴 `truyen_kieu -CONTAINS-> verse_0014` | Truyện Kiều, câu 14. |  |  |  |
| 🔴 `truyen_kieu -CONTAINS-> verse_0016` | Truyện Kiều, câu 16. |  |  |  |
| 🔴 `truyen_kieu -CONTAINS-> verse_0017` | Truyện Kiều, câu 17. |  |  |  |
| 🔴 `truyen_kieu -CONTAINS-> verse_0019` | Truyện Kiều, câu 19. |  |  |  |
| 🔴 `truyen_kieu -CONTAINS-> verse_0020` | Truyện Kiều, câu 20. |  |  |  |
| 🔴 `truyen_kieu -INSPIRED_BY-> kim_van_kieu_truyen` | Truyện Kiều phỏng theo Kim Vân Kiều truyện. |  |  |  |
| 🔴 `kim_van_kieu_truyen -WRITTEN_BY-> thanh_tam_tai_nhan` | Kim Vân Kiều truyện — Thanh Tâm Tài Nhân. |  |  |  |
| 🔴 `verse_0003 -USES_ALLUSION-> be_dau` | 'bể dâu' trong câu 3. |  |  |  |
| 🔴 `be_dau -DERIVED_FROM-> thuong_hai_tang_dien` | 'bể dâu' < 滄海桑田. |  |  |  |
| 🔴 `be_dau -SYMBOLIZES-> vo_thuong` | bể dâu tượng trưng lẽ biến thiên. |  |  |  |
| 🔴 `verse_0011 -DESCRIBES-> vuong_vien_ngoai` | câu 11 giới thiệu Vương viên ngoại. |  |  |  |
| 🔴 `verse_0014 -DESCRIBES-> vuong_quan` | câu 14 giới thiệu Vương Quan. |  |  |  |
| 🔴 `verse_0016 -DESCRIBES-> thuy_kieu` | câu 16. |  |  |  |
| 🔴 `verse_0016 -DESCRIBES-> thuy_van` | câu 16. |  |  |  |
| 🔴 `verse_0017 -DESCRIBES-> thuy_kieu` | câu 17 tả chung hai chị em. |  |  |  |
| 🔴 `verse_0017 -DESCRIBES-> thuy_van` | câu 17 tả chung hai chị em. |  |  |  |
| 🔴 `verse_0019 -DESCRIBES-> thuy_van` | câu 19 tả Thúy Vân. |  |  |  |
| 🔴 `verse_0020 -DESCRIBES-> thuy_van` | câu 20 tả Thúy Vân. |  |  |  |
| 🔴 `hong_nhan_bac_menh -BELONGS_TO-> hong_nhan_bac_menh_theme` | Gom cụm curatorial. |  |  |  |
| 🔴 `tai_menh_tuong_do -BELONGS_TO-> hong_nhan_bac_menh_theme` | Gom cụm curatorial. |  |  |  |
| 🔴 `vo_thuong -BELONGS_TO-> hong_nhan_bac_menh_theme` | Gom cụm curatorial. |  |  |  |
| 🔴 `verse_0001 -BELONGS_TO-> hong_nhan_bac_menh_theme` | câu 1–2 nêu tài mệnh. |  |  |  |
| 🔴 `verse_0002 -BELONGS_TO-> hong_nhan_bac_menh_theme` | câu 1–2 nêu tài mệnh. |  |  |  |
| 🔴 `verse_0003 -BELONGS_TO-> hong_nhan_bac_menh_theme` | câu 3 — bể dâu/biến thiên. |  |  |  |
| 🔴 `verse_0006 -BELONGS_TO-> hong_nhan_bac_menh_theme` | câu 6 — má hồng đánh ghen. |  |  |  |
| 🔴 `thuy_kieu -BELONGS_TO-> hong_nhan_bac_menh_theme` | Thúy Kiều là hiện thân hồng nhan bạc mệnh. |  |  |  |
| 🔴 `hang_nga -BELONGS_TO-> my_nhan_tho_nom` | Hằng Nga thuộc motif mỹ nhân/vầng trăng. |  |  |  |
| 🔴 `truyen_kieu -CONTAINS-> verse_0005` | Truyện Kiều, câu 5. |  |  |  |
| 🔴 `truyen_kieu -CONTAINS-> verse_0023` | Truyện Kiều, câu 23. |  |  |  |
| 🔴 `truyen_kieu -CONTAINS-> verse_0025` | Truyện Kiều, câu 25. |  |  |  |
| 🔴 `truyen_kieu -CONTAINS-> verse_0026` | Truyện Kiều, câu 26. |  |  |  |
| 🔴 `truyen_kieu -CONTAINS-> verse_0027` | Truyện Kiều, câu 27. |  |  |  |
| 🔴 `truyen_kieu -CONTAINS-> verse_0028` | Truyện Kiều, câu 28. |  |  |  |
| 🔴 `truyen_kieu -CONTAINS-> verse_0029` | Truyện Kiều, câu 29. |  |  |  |
| 🔴 `truyen_kieu -CONTAINS-> verse_0030` | Truyện Kiều, câu 30. |  |  |  |
| 🔴 `verse_0005 -USES_ALLUSION-> bi_sac_tu_phong` | 'bỉ sắc tư phong' trong câu 5. |  |  |  |
| 🔴 `verse_0006 -USES_ALLUSION-> hong_nhan` | 'má hồng' (câu 6) = hồng nhan. |  |  |  |
| 🔴 `verse_0025 -USES_ALLUSION-> thu_thuy` | 'làn thu thủy' (câu 25). |  |  |  |
| 🔴 `verse_0025 -USES_ALLUSION-> xuan_son` | 'nét xuân sơn' (câu 25). |  |  |  |
| 🔴 `verse_0027 -USES_ALLUSION-> nghieng_nuoc_nghieng_thanh` | 'nghiêng nước nghiêng thành' (câu 27). |  |  |  |
| 🔴 `nghieng_nuoc_nghieng_thanh -DERIVED_FROM-> khuynh_quoc_khuynh_thanh` | < 傾國傾城. |  |  |  |
| 🔴 `bi_sac_tu_phong -SYMBOLIZES-> tai_menh_tuong_do` | bỉ sắc tư phong ~ tài mệnh khó vẹn. |  |  |  |
| 🔴 `hong_nhan -SYMBOLIZES-> ve_dep_ly_tuong` | hồng nhan ~ vẻ đẹp. |  |  |  |
| 🔴 `thu_thuy -SYMBOLIZES-> ve_dep_ly_tuong` | thu thủy ~ mắt đẹp. |  |  |  |
| 🔴 `xuan_son -SYMBOLIZES-> ve_dep_ly_tuong` | xuân sơn ~ mày đẹp. |  |  |  |
| 🔴 `nghieng_nuoc_nghieng_thanh -SYMBOLIZES-> ve_dep_ly_tuong` | tuyệt sắc ~ vẻ đẹp lý tưởng. |  |  |  |
| 🔴 `verse_0023 -DESCRIBES-> thuy_kieu` | câu 23 tả Kiều. |  |  |  |
| 🔴 `verse_0026 -DESCRIBES-> thuy_kieu` | câu 26 tả nhan sắc Kiều. |  |  |  |
| 🔴 `verse_0027 -DESCRIBES-> thuy_kieu` | câu 27 tả sắc Kiều. |  |  |  |
| 🔴 `verse_0028 -DESCRIBES-> thuy_kieu` | câu 28 tả tài sắc Kiều. |  |  |  |
| 🔴 `verse_0029 -DESCRIBES-> thuy_kieu` | câu 29 tả tài Kiều. |  |  |  |
| 🔴 `verse_0030 -DESCRIBES-> thuy_kieu` | câu 30 tả tài Kiều. |  |  |  |
| 🔴 `verse_0005 -BELONGS_TO-> hong_nhan_bac_menh_theme` | câu 5 — tài mệnh. |  |  |  |
| 🔴 `verse_0026 -BELONGS_TO-> hong_nhan_bac_menh_theme` | hoa ghen liễu hờn — điềm bạc mệnh. |  |  |  |
| 🔴 `hong_nhan -BELONGS_TO-> hong_nhan_bac_menh_theme` | hồng nhan ~ hồng nhan bạc mệnh. |  |  |  |
| 🔴 `hong_nhan -BELONGS_TO-> my_nhan_tho_nom` | hồng nhan ~ motif mỹ nhân. |  |  |  |
| 🔴 `thu_thuy -BELONGS_TO-> my_nhan_tho_nom` | motif mỹ nhân. |  |  |  |
| 🔴 `xuan_son -BELONGS_TO-> my_nhan_tho_nom` | motif mỹ nhân. |  |  |  |
| 🔴 `nghieng_nuoc_nghieng_thanh -BELONGS_TO-> my_nhan_tho_nom` | motif mỹ nhân. |  |  |  |
| 🔴 `truyen_kieu -CONTAINS-> verse_0015` | Truyện Kiều, câu 15. |  |  |  |
| 🔴 `truyen_kieu -WRITTEN_BY-> nguyen_du` | Tác giả Truyện Kiều là Nguyễn Du. |  |  |  |
| 🔴 `verse_0015 -USES_ALLUSION-> to_nga` | 'tố nga' trong câu 15 là điển chỉ người đẹp. |  |  |  |
| 🔴 `verse_0015 -DESCRIBES-> thuy_kieu` | 'hai ả tố nga' = Kiều và Vân (câu 15–16). |  |  |  |
| 🔴 `verse_0015 -DESCRIBES-> thuy_van` | 'hai ả tố nga' = Kiều và Vân (câu 15–16). |  |  |  |
| 🔴 `to_nga -DERIVED_FROM-> hang_nga` | Tố Nga (素娥) là tên khác của Hằng Nga (嫦娥). |  |  |  |
| 🔴 `to_nga -SYMBOLIZES-> ve_dep_ly_tuong` | Điển Tố Nga biểu trưng vẻ đẹp lý tưởng. |  |  |  |
| 🔴 `hang_nga -SYMBOLIZES-> ve_dep_ly_tuong` | Hình tượng Hằng Nga gắn với cái đẹp/sự thanh khiết. |  |  |  |
| 🔴 `to_nga -ALSO_USED_BY-> ho_xuan_huong` | CẦN KIỂM CHỨNG — bài thơ cụ thể của Hồ Xuân Hương dùng điển Tố Nga chưa được xác định. |  |  |  |
| 🔴 `ho_xuan_huong -CONTRASTS_WITH-> ve_dep_ly_tuong` | CẦN KIỂM CHỨNG — giọng mỉa mai của HXH với mô-típ 'mỹ nhân' cần dẫn chứng văn bản. |  |  |  |
| 🔴 `to_nga -BELONGS_TO-> my_nhan_tho_nom` | Gom cụm curatorial. |  |  |  |
| 🔴 `thuy_kieu -BELONGS_TO-> my_nhan_tho_nom` | Gom cụm curatorial. |  |  |  |
| 🔴 `thuy_van -BELONGS_TO-> my_nhan_tho_nom` | Gom cụm curatorial. |  |  |  |
| 🔴 `ve_dep_ly_tuong -BELONGS_TO-> my_nhan_tho_nom` | Gom cụm curatorial. |  |  |  |
