## Slide 1

HÀNH TRÌNH KHO BÁU

Nền tảng AI biến văn hóa truyền thống Việt Nam thành hành trình khám phá cho người trẻ

AI Agent   ·   RAG   ·   Knowledge Graph   ·   Data Science

Đề xuất kỹ thuật POC / MVP  ·  v1.0

## Slide 2

VẤN ĐỀ

Người trẻ không thiếu thông tin về văn hóa.

Họ thiếu lý do để quan tâm.

Nhu cầu CÓ THẬT

Làn sóng cổ phục, indie game sử Việt, MV dùng chất liệu dân gian đang bùng nổ. Không cần ‘khơi dậy’.

Nhưng tiếp cận thì KHÔ

Tri thức rời rạc, nặng ngữ cảnh, phần lớn dạng sách giấy hoặc tra cứu khô khan.

Giải pháp hiện tại THẤT BẠI

Chatbot, app từ điển, website tra cứu — biến văn hóa thành bài giảng, không phải trải nghiệm.

2

## Slide 3

GIẢI PHÁP

Tổ chức văn hóa thành một BẢN ĐỒ KHÁM PHÁ— nơi mỗi người tự vẽ nên hành trình của riêng mình.

“Node là kiến thức. Edge là trí tuệ.”

Phần thưởng không phải điểm số — mà là khoảnh khắc tự khám phá ra một kết nối bất ngờ giữa hai điều tưởng không liên quan, và bản đồ tri thức của bạn bừng sáng thêm một vùng mới.

3

## Slide 4

TRIẾT LÝ THIẾT KẾ

Ba nguyên tắc chi phối mọi quyết định

01

Discovery

over instruction

Người chơi tự khám phá, không bị giảng bài. Học qua osmosis, không qua quiz.

02

Connection

over collection

Giá trị nằm ở kết nối (edge), không phải số lượng tri thức biết (node).

03

Creation

over consumption

Đỉnh cao là khi người chơi tạo ra cái mới từ chất liệu đã học.

4

## Slide 5

LUỒNG DEMO A · NGƯỜI CHƠI MỚI

Khoa, 24t, không quan tâm văn hóa — vẫn bị hook trong 3 phút

Phút 0

Mở app

Bản đồ Việt Nam mờ sương, vài điểm sáng nhấp nháy. Tap Thăng Long vì gần nhà.

Phút 1

Mystery hook

‘Năm 1010, một người thấy rồng bay lên từ mặt sông — thật hay bịa?’

Phút 2

NPC phản hồi

Ông lão câu cá: ‘Vậy sao thành phố con đang ở tên là Thăng Long — Rồng Bay Lên?’

Phút 3

AHA đầu tiên

‘Ồ, tên thành phố mình ở bắt nguồn từ đó!’ Fog-of-war sáng lên vùng mới.

5

## Slide 6

LUỒNG DEMO B · KHOẢNH KHẮC ‘AHA’

Từ một câu Kiều → một kết nối bất ngờ

![diagram_aha.png](assets-slides/media/image-6-1.png "Image 0")

Tap câu Kiều

‘Đầu lòng hai ả tố nga’

Scholar giải thích

Tố Nga = Hằng Nga, vẻ đẹp lý tưởng

KG reveal

Hồ Xuân Hương cũng dùng điển này — nhưng MỈA MAI!

Fog sáng lên

Cả cụm ‘mỹ nhân trong thơ Nôm’ bừng sáng

6

## Slide 7

MỘT ENGINE — NHIỀU MẢNG VĂN HÓA

Kiến trúc không khóa vào Truyện Kiều

Điển tích văn học

Tố Nga → Hồ Xuân Hương mỉa mai

POC

Ẩm thực & vũ trụ quan

Bánh chưng → hoa văn trống đồng

Sau

Thần thoại nguồn gốc

Con Rồng cháu Tiên → hợp nhất núi-biển

Sau

Lễ hội

Hội Gióng → cụm Tứ Bất Tử

Sau

Cổ phục & nghi lễ

Áo Nhật Bình → hầu đồng → hát văn

Sau

Âm nhạc dân gian

MV pop → xẩm → tín ngưỡng thờ Mẫu

Sau

Mọi mảng dùng chung 8 node type + edge vocabulary. Thêm mảng = thêm dữ liệu, không xây lại hệ thống. POC chỉ build mảng điển tích.

7

## Slide 8

KIẾN TRÚC

12 module: 9 cốt lõi + 3 hạ tầng

![diagram_modules.png](assets-slides/media/image-8-1.png "Image 0")

Đọc sơ đồ

Tier 1 — Core Spine (POC)

M1-M5: KG, RAG, Map, Scholar, NPC

Tier 2 — MVP Supporting

M6-M9: Director, Player State, Onboarding, Guard

Hạ tầng (bổ sung)

M10 Ingestion, M11 Analytics, M12 User/Session

Mũi tên A → B nghĩa là A cần B

8

## Slide 9

KNOWLEDGE GRAPH — TRÁI TIM HỆ THỐNG

Mỗi edge là một ‘aha moment’ tiềm năng

![diagram_kg_schema.png](assets-slides/media/image-9-1.png "Image 0")

8 node types

Work, Verse, Allusion, Source, Concept, Author, Character, Theme

Edge vocabulary

Nguồn gốc:  DERIVED_FROM, VARIANT_OF

Ngữ cảnh:  USES_ALLUSION, WORN_DURING

Ý nghĩa:  SYMBOLIZES, CONTRASTS, ALSO_USED_BY

9

## Slide 10

CHIẾN LƯỢC XÂY KG

Nhỏ mà dày — chất lượng edge hơn số lượng node

CÁCH SAI

500

node rời rạc

Ấn tượng trên giấy, nhưng ít kết nối → ít aha moment, người chơi lướt qua trong 10 phút.

CÁCH ĐÚNG

50

node kết nối dày

Mỗi node có 3-5 edge có ý nghĩa, mỗi cụm có ít nhất 1 ‘aha edge’. Người chơi ở lại 2 giờ.

10

## Slide 11

DATA SCIENCE — TẠO TRI THỨC MỚI

Không chỉ trình bày lại tri thức cũ

Offline — Cultural Insight

- Clustering lễ hội → phát hiện ‘họ văn hóa’
- Stylometric → dấu vân tay điển cố của tác giả
- Motif lineage → dòng chảy qua thế kỷ
- Extinction risk → ưu tiên bảo tồn di sản

Online — Per Player

- Mastery map — biết gì, hiểu bao sâu
- Interest vector — thích mảng nào
- Curiosity frontier — sắp tò mò về gì
- Next-best-node — gợi ý khám phá tiếp

11

## Slide 12

CHI PHÍ & HIỆU NĂNG

Kiến trúc kiểm soát được chi phí — không ‘đốt tiền mỗi lần tap’

Insight cốt lõi

Phần lớn nội dung văn hóa là TĨNH (giải thích ‘Tố Nga là gì’ không đổi) → pre-compute và cache 1 lần. Chỉ phần CÁ NHÂN HÓA mới gọi LLM live.

1-2

LLM call live / tương tác

thay vì 3-4 full Sonnet — khác biệt 5-10 lần

\< 2s

Latency mục tiêu

cache hit tức thì + chạy song song + streaming

0

Chi phí sinh lại nội dung

pre-compute offline, người chơi không tốn gì

12

## Slide 13

ROADMAP

6 tuần POC — vertical slice ‘luồng Tố Nga’

![diagram_roadmap.png](assets-slides/media/image-13-1.png "Image 0")

13

## Slide 14

MVP ĐEM LẠI GÌ CHO NGƯỜI DÙNG

Mỗi nhóm vào vì lý do khác — nhận giá trị khác

Học sinh ôn thi

Hiểu SÂU thay vì học vẹt — nhớ lâu vì tự khám phá

Gen Z tò mò

Truy nguồn từ MV/cổ phục về cội nguồn — ‘văn hóa này là của mình’

Phụ huynh

Truyện cổ tích tương tác, đúng văn hóa, thay YouTube Kids

Người yêu văn hóa

Khám phá không giới hạn; bản đồ cá nhân đáng chia sẻ

Giáo viên / nhà nghiên cứu

Mạng lưới có citation, dị bản, liên văn bản — sách giấy không làm được

14

## Slide 15

ĐỊNH NGHĨA THÀNH CÔNG

POC thành công khi đo được một khoảnh khắc

Một người dùng mới — chưa biết gì về văn hóa — trong vòng 10 phút:

1   được NPC dẫn vào một câu Kiều

2   hiểu điển Tố Nga qua đối thoại

3   tự tap khám phá kết nối bất ngờ tới Hồ Xuân Hương

4   thấy fog-of-war sáng lên một cụm mới

5   và THỐT LÊN: ‘ồ, hóa ra thế’

15

## Slide 16

ĐỀ XUẤT

Cần gì để bắt đầu

Đồng thuận scope POC

Vertical slice luồng Tố Nga: 50 node, 6 tuần

Nhân lực

Team nhỏ + 1 chuyên gia văn hóa cộng tác từ tuần 1

Bắt tay M10 trước

Content ingestion + seed 50 node — không có data thì không test được gì

16

## Slide 17

Văn hóa không cần được ‘bảo tồn’.

Nó cần được khám phá lại — mỗi ngày, bởi thế hệ mới.

Hành Trình Kho Báu
