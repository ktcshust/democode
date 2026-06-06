**HÀNH TRÌNH KHO BÁU**

Đặc tả kỹ thuật: Knowledge Graph & 9 Module cốt lõi (POC/MVP)

──────────

Nội dung: Rà soát module · Thiết kế Knowledge Graph · Plan KG · Đặc tả 9+3 module · Roadmap

Tài liệu kỹ thuật — Phiên bản 1.0 — Tháng 4/2026

**TÀI LIỆU NỘI BỘ**

**0. Tóm tắt & cách đọc tài liệu**

Tài liệu này phục vụ việc xây POC (Proof of Concept) rồi nâng lên MVP cho nền tảng “Hành Trình Kho Báu”. Nó trả lời 4 câu hỏi theo thứ tự:

1.  **9 module đã đủ chưa?** Rà soát và chỉ ra 3 lỗ hổng cần bổ sung (Phần 1).

2.  **Knowledge Graph trông như thế nào?** Schema node/edge, ví dụ cụ thể (Phần 2).

3.  **Xây Knowledge Graph ra sao?** Chiến lược seeding, nguồn dữ liệu, quy trình kiểm chứng (Phần 3).

4.  **9 (+3) module triển khai thế nào?** Đặc tả từng module + thứ tự build + roadmap (Phần 4-5).

> **Nguyên tắc xuyên suốt**
>
> POC không cần đầy đủ tính năng — chỉ cần chứng minh được ‘magic’: khoảnh khắc người chơi tự khám phá ra một edge bất ngờ và fog-of-war sáng lên. Nếu một luồng (‘luồng Tố Nga’) chạy mượt end-to-end, concept đã được chứng minh.

**1. Rà soát danh sách module: 9 đã đủ chưa?**

9 module ban đầu chia 2 tier: Tier 1 (Core Spine) gồm M1-M5 là tối thiểu cho POC; Tier 2 (MVP Supporting) gồm M6-M9 thêm vào khi lên MVP. Rà soát kỹ với con mắt triển khai thật, 9 module này phủ tốt core game loop (Encounter → Deep Dive → Connection), nhưng có 3 lỗ hổng hạ tầng sẽ khiến team vấp khi bắt tay vào việc.

**1.1 Bản đồ phụ thuộc giữa các module**

<img src="assets-dacta/media/2fc54aebd68ccc360e30a23fb4320cb5be4e93bc.png" style="width:5.83333in;height:4.5in" />

*Hình 1. Sơ đồ phụ thuộc: mũi tên A → B nghĩa là A cần B. Xanh dương = Tier 1 (POC), xanh lá = Tier 2 (MVP), cam = 3 module hạ tầng đề xuất bổ sung.*

**1.2 Ba lỗ hổng cần bổ sung**

Đây là 3 module hạ tầng KHÔNG có trong danh sách 9 ban đầu nhưng cần thiết để hệ thống chạy thật:

**M10 — Content Ingestion & Authoring**

**Lỗ hổng \#1.** 9 module gốc LƯU nội dung (M1, M2) nhưng KHÔNG có gì mô tả nội dung ĐƯỢC TẠO RA và NẠP VÀO bằng cách nào. Với 50 node có thể làm tay, nhưng vẫn cần format chuẩn + load script + công cụ cho chuyên gia nhập liệu.

**Features chính:**

- Authoring format chuẩn (YAML/JSON schema cho node & edge)

- Load/validate script đẩy vào KG

- OCR wrapper (VietOCR / Claude Vision) cho tư liệu scan

- LLM-assisted extraction: text thô → KG triples (có human review)

**Acceptance criteria:** Nhập 50 node Kiều từ format chuẩn, validate pass, load vào M1 thành công

**M11 — Analytics & Telemetry**

**Lỗ hổng \#2.** Để CHỨNG MINH ‘magic’ hoạt động, bắt buộc phải đo: edge nào được khám phá, time-on-node, người chơi rớt ở đâu, NPC nào engage. Player State (M7) là cho cá nhân hóa — khác với product analytics. Thiếu cái này là bay mù.

**Features chính:**

- Event tracking (node view, edge reveal, NPC interaction, drop-off)

- Aha-moment funnel — đo tỉ lệ đạt khoảnh khắc kết nối

- Retention & session metrics

- Dashboard nội bộ

**Acceptance criteria:** Track được full funnel của 1 phiên chơi, đo được ‘time to first aha’

**M12 — User & Session**

**Lỗ hổng \#3.** ‘Bản đồ cá nhân’ yêu cầu lưu trạng thái theo từng người. M7 (Player State) ngầm giả định đã có user để gắn state. Cần lớp nền này dù nhẹ.

**Features chính:**

- Đăng nhập nhẹ (guest / email / social)

- Session persistence

- Lưu bản đồ cá nhân theo user

- API/backend connective layer

**Acceptance criteria:** Bản đồ cá nhân lưu và khôi phục đúng sau khi đăng nhập lại

> **Kết luận Phần 1**
>
> 9 module gốc đủ cho phần ‘trải nghiệm’, nhưng cần thêm M10 (nạp dữ liệu), M11 (đo lường), M12 (user/session) làm nền. Tổng cộng 12 module. M10 nên làm SỚM NHẤT vì không có dữ liệu thì không test được gì.

**2. Knowledge Graph: thiết kế chi tiết**

Knowledge Graph (KG) là trái tim của toàn hệ thống. Triết lý cốt lõi: giá trị nằm ở EDGE (kết nối), không phải NODE (số lượng tri thức). Mỗi edge là một ‘aha moment’ tiềm năng. Vì vậy KG được thiết kế để tối đa hóa các kết nối bất ngờ, có ý nghĩa.

> **Quyết định thiết kế quan trọng**
>
> Node là kiến thức, edge là trí tuệ. 50 node được kết nối dày với edge bất ngờ tạo nhiều aha moment hơn 500 node rời rạc. POC ưu tiên CHẤT LƯỢNG EDGE hơn số lượng node.

**2.1 Node types (cho POC tập trung vào Truyện Kiều)**

POC dùng 8 loại node. Lưu ý quyết định về độ hạt (granularity): với Kiều, ‘câu thơ’ (Verse) là một node riêng — đủ nhỏ để tạo nhiều điểm vào, đủ lớn để mang nghĩa trọn vẹn.

| **Node type** | **Ví dụ** | **Attributes chính** |
|----|----|----|
| Work (Tác phẩm) | Truyện Kiều | tiêu đề, tác giả, thời kỳ, thể loại, ngôn ngữ gốc |
| Verse (Câu thơ) | ‘Đầu lòng hai ả tố nga’ | số câu, văn bản, vị trí trong tác phẩm, ghi chú |
| Allusion (Điển tích) | Tố Nga | tên, nghĩa gốc, nghĩa phái sinh VN, độ phổ biến |
| Source (Nguồn Hán) | Hằng Nga 嫦娥 | nguyên văn Hán, xuất xứ (Sử Ký, Đường Thi...), dịch nghĩa |
| Concept (Khái niệm) | Vẻ đẹp lý tưởng | định nghĩa, phạm trù (thẩm mỹ/đạo đức/tín ngưỡng) |
| Author (Tác giả) | Nguyễn Du, Hồ Xuân Hương | tên, thời kỳ, phong cách, tác phẩm tiêu biểu |
| Character (Nhân vật) | Thúy Kiều, Thúy Vân | tên, vai trò, mô tả, tác phẩm xuất hiện |
| Theme/Motif (Cụm) | Mỹ nhân trong thơ Nôm | tên cụm, mô tả, node thành viên |

Khi mở rộng MVP, thêm các node type của 3 mảng lớn: Costume (trang phục), Festival (lễ hội), Music (âm nhạc/diễn xướng), Location (địa điểm), Time Period (thời kỳ) — như đã mô tả trong tài liệu kiến trúc tổng.

**2.2 Edge types — ‘từ vựng kết nối’**

Edge type được thiết kế để mỗi lần traverse đều tiềm ẩn một khám phá. Chia 3 nhóm ngữ nghĩa:

| **Nhóm** | **Edge type** | **Ý nghĩa** |
|----|----|----|
| Nguồn gốc | DERIVED_FROM | Điển tích bắt nguồn từ nguồn Hán nào |
|  | VARIANT_OF | Dị bản của một câu/tác phẩm |
|  | INSPIRED_BY / EVOLVED_INTO | Lấy cảm hứng / tiến hóa thành (xuyên thời gian) |
| Ngữ cảnh | CONTAINS | Tác phẩm chứa câu thơ |
|  | USES_ALLUSION | Câu thơ sử dụng điển tích |
|  | WRITTEN_BY / DESCRIBES | Tác phẩm của tác giả / câu mô tả nhân vật |
| Ý nghĩa | SYMBOLIZES | Điển/hình ảnh tượng trưng cho khái niệm |
|  | ALSO_USED_BY | Điển này còn được tác giả khác dùng (→ aha!) |
|  | CONTRASTS_WITH | Cách dùng đối lập (Hồ Xuân Hương vs Nguyễn Du) |
|  | BELONGS_TO / MODERNIZED_AS | Thuộc cụm chủ đề / được hiện đại hóa thành |

**2.3 Sơ đồ schema**

<img src="assets-dacta/media/fffc01d3f854f310cb94c8f92bb97de499039e0b.png" style="width:6.25in;height:3.125in" />

*Hình 2. Schema quan hệ giữa các node type. Mũi tên cam (ALSO_USED_BY) là loại edge tạo ra khoảnh khắc khám phá xuyên tác giả.*

**2.4 Ví dụ cụ thể: subgraph ‘Tố Nga’**

Đây là subgraph thực tế minh họa một ‘aha moment’ hoàn chỉnh — chính là vertical slice mà POC cần làm chạy được:

<img src="assets-dacta/media/e823693b152780dea988ec9bcf3d3bee44e81160.png" style="width:6.25in;height:3.64583in" />

*Hình 3. Người chơi bắt đầu từ câu Kiều (xanh), khám phá điển Tố Nga (đỏ = hub), rồi bất ngờ phát hiện Hồ Xuân Hương dùng cùng điển nhưng mỉa mai (xanh lá = contrast). Cụm chủ đề và các node ‘?’ (cam, nét đứt) là frontier đang gợi mời.*

Biểu diễn dưới dạng triple (đây cũng là format M10 sẽ nạp):

> Verse("Đầu lòng hai ả tố nga") --USES_ALLUSION--> Allusion("Tố Nga")
>
> Allusion("Tố Nga") --DERIVED_FROM--> Source("Hằng Nga 嫦娥")
>
> Allusion("Tố Nga") --SYMBOLIZES--> Concept("Vẻ đẹp lý tưởng")
>
> Allusion("Tố Nga") --ALSO_USED_BY--> Author("Hồ Xuân Hương")
>
> Author("Hồ Xuân Hương") --CONTRASTS_WITH--> Concept("Vẻ đẹp lý tưởng")
>
> Allusion("Tố Nga") --BELONGS_TO--> Theme("Mỹ nhân trong thơ Nôm")

**3. Plan xây dựng Knowledge Graph**

**3.1 Chiến lược seeding: ‘nhỏ mà dày’**

Sai lầm phổ biến nhất là nhập node quá rộng quá sớm. Chiến lược ngược lại: chọn một vùng hẹp (10 câu Kiều đầu) và kết nối nó CỰC DÀY, đảm bảo mỗi node có 3-5 edge có ý nghĩa.

- **Vòng 1 (tuần 1):** 10 câu Kiều đầu + ~20 điển tích + nguồn Hán + khái niệm ≈ 50 node, ~120 edge.

- **Vòng 2:** thêm cross-author edges (Hồ Xuân Hương, Nguyễn Trãi dùng cùng điển) — đây là edge tạo aha.

- **Vòng 3:** thêm theme clusters để fog-of-war có ‘vùng’ sáng lên khi khám phá.

**3.2 Nguồn dữ liệu**

| **Nguồn** | **Dùng cho** |
|----|----|
| Truyện Kiều (bản chú giải Đào Duy Anh, Nguyễn Thạch Giang) | Văn bản câu thơ + chú thích điển tích gốc |
| Từ điển điển cố (Đinh Gia Khánh, Nguyễn Thạch Giang) | Nội dung node Allusion + Source |
| Nomna.org / Nomfoundation | Corpus Hán-Nôm, nguyên văn Hán của điển tích |
| Thơ Hồ Xuân Hương, Nguyễn Trãi (corpus số hóa) | Cross-author edges (ALSO_USED_BY, CONTRASTS) |
| Chuyên gia văn học (cộng tác viên) | Kiểm chứng & bổ sung edge ý nghĩa |

**3.3 Tiêu chí chất lượng (quality gate)**

- **Mỗi node phải có nguồn:** không node nào vào KG mà thiếu citation.

- **Edge density tối thiểu:** trung bình ≥ 3 edge/node, không có node cô lập.

- **Ít nhất 1 ‘aha edge’ mỗi cụm:** mỗi vùng phải có ít nhất một kết nối bất ngờ (cross-domain/cross-author).

- **Expert verified:** 100% node/edge được chuyên gia văn hóa duyệt trước khi vào POC.

**3.4 Tooling tiến hóa theo giai đoạn**

| **Giai đoạn** | **Quy mô** | **Công cụ** |
|----|----|----|
| POC | 50-100 node | JSON/YAML + networkx (Python). Đơn giản, đủ dùng. |
| MVP | 200-1000 node | Neo4j hoặc Memgraph + Cypher. Có graph query thật. |
| Scale | 10k+ node | Neo4j cluster + vector DB tách riêng (Qdrant). |

**3.5 Quy trình nhập liệu & kiểm chứng (M10 workflow)**

1.  **Extract:** LLM trích triple từ văn bản chú giải (text → candidate node/edge).

2.  **Review:** chuyên gia văn hóa duyệt từng candidate trên giao diện đơn giản (accept/edit/reject).

3.  **Validate:** script kiểm tra schema + edge density + citation đầy đủ.

4.  **Load:** đẩy vào KG (M1), index nội dung vào vector store (M2).

5.  **Verify:** Guard agent (M9) chạy fact-check tự động làm lớp kiểm tra thứ hai.

**4. Đặc tả 9 module cốt lõi**

Mỗi module gồm: mục đích, features, use cases, tech stack, phụ thuộc, và acceptance criteria (tiêu chí nghiệm thu — dùng để biết module ‘xong’).

**4.1 Tier 1 — Core Spine (POC bắt buộc)**

**M1 — Knowledge Graph Engine**

**Vai trò:** Xương sống

**Mục đích.** Lưu trữ và truy vấn mạng lưới tri thức văn hóa dưới dạng đồ thị node-edge. Đây là trung tâm mà mọi module khác kết nối tới.

**Features chính:**

- Node/Edge CRUD (tạo, đọc, sửa, xóa)

- Neighborhood query — lấy các node lân cận của một node

- Path-finding — tìm đường kết nối giữa 2 node bất kỳ

- Edge typing & filtering theo loại quan hệ

- Subgraph extraction — trích cụm con để render lên map

**Use cases:**

- “Node nào kết nối trực tiếp với Tố Nga?”

- “Có đường đi nào từ Kiều đến Hồ Xuân Hương không, qua những gì?”

- “Lấy toàn bộ cụm ‘mỹ nhân trong thơ Nôm’ để hiển thị”

**Tech:** POC: networkx/graphology + JSON store (đủ cho 50-100 node). MVP: Neo4j hoặc Memgraph khi node vượt vài nghìn.

**Phụ thuộc:** M10 (Content Ingestion) cấp dữ liệu vào

**Acceptance criteria:** Query neighborhood + path-finding chạy đúng trên 50 node test, trả về \< 200ms

**M2 — Content & Retrieval (RAG)**

**Vai trò:** Kho tri thức

**Mục đích.** Lưu nội dung chi tiết cho mỗi node (đa lớp: Hán gốc / dịch nghĩa / cách dùng) và cho phép truy xuất semantic + lexical.

**Features chính:**

- Layered content store — mỗi node có nhiều lớp nội dung

- Hybrid retrieval: BM25 (từ Hán-Việt, từ cổ) + semantic search

- Citation tracking — mỗi đoạn nội dung gắn nguồn gốc

- Chunking & embedding pipeline

**Use cases:**

- “Giải thích điển Tố Nga” → trả về nội dung 3 lớp kèm nguồn

- “Cho xem dị bản câu này”

- Tìm node liên quan theo ngữ nghĩa khi user hỏi tự do

**Tech:** Qdrant (local cho POC) hoặc FAISS in-memory. Embedding: multilingual-e5-large.

**Phụ thuộc:** M10 (nội dung), M1 (gắn content vào node)

**Acceptance criteria:** Truy xuất đúng nội dung + citation cho 50 node, hybrid search vượt pure-semantic về độ chính xác trên từ Hán-Việt

**M3 — Discovery Map UI**

**Vai trò:** Ngôi sao của demo

**Mục đích.** Giao diện bản đồ tri thức cá nhân với cơ chế fog-of-war — nơi người chơi nhìn thấy và cảm nhận “magic” của việc khám phá edge.

**Features chính:**

- Force-directed graph (D3.js) với physics simulation

- 3 trạng thái node: discovered (sáng) / frontier (nhấp nháy gợi mời) / hidden

- Animation reveal edge mới — khoảnh khắc “aha”

- Cluster gravity theo chủ đề

- Lưu & load bản đồ cá nhân

- Pan/zoom/tap interaction

**Use cases:**

- Explore bản đồ tự do

- Tap node frontier để mở → fog sáng dần

- Xem bản đồ cá nhân của riêng mình

**Tech:** React + D3.js force layout. State management cho fog-of-war.

**Phụ thuộc:** M1 (graph data), M4 (nội dung khi tap), M5 (NPC dialogue), M6 (gợi ý frontier)

**Acceptance criteria:** Render 50 node mượt, tap reveal hoạt động, animation edge mới rõ ràng, bản đồ lưu được giữa session

**M4 — Scholar Agent**

**Vai trò:** Người giải thích

**Mục đích.** Agent trả lời câu hỏi về bất kỳ node nào, dựa trên RAG, có citation, điều chỉnh độ sâu theo người dùng.

**Features chính:**

- RAG-powered Q&A trên corpus văn hóa

- Citation enforcement — mọi khẳng định gắn nguồn

- Adaptive depth (theo level user tự khai / player model)

- Cross-reference dị bản & truy nguyên điển tích

**Use cases:**

- “Tố nga nghĩa là gì?”

- “Tại sao Nguyễn Du chọn điển này?”

- “Điển này còn ai dùng nữa không?”

**Tech:** Claude Sonnet + RAG chain (LangChain/LlamaIndex). Single agent, chưa cần orchestration.

**Phụ thuộc:** M2 (RAG), M1 (KG context)

**Acceptance criteria:** Trả lời chính xác có citation cho 20 câu hỏi test, không hallucinate (verify bởi M9)

**M5 — Narrator / NPC**

**Vai trò:** Biến textbook thành game

**Mục đích.** Hệ thống NPC có persona, giới thiệu node qua đối thoại kể chuyện thay vì đoạn văn khô khan. Đây là khác biệt sống còn giữa game và wiki.

**Features chính:**

- 2-3 NPC persona (cô thư sinh, bà bán hàng, ông lão câu cá...)

- In-character dialogue grounded trong nội dung Scholar

- Curiosity hook — gợi mở tò mò thay vì giảng giải

- Giọng điệu & từ vựng theo persona/thời kỳ

**Use cases:**

- NPC kể chuyện gợi mở khi user vào vùng mới

- NPC phản hồi câu hỏi in-world

- NPC dẫn dắt sang node tiếp theo tự nhiên

**Tech:** GPT-4o-mini fine-tuned hoặc Claude với system prompt persona. Lấy fact từ M4.

**Phụ thuộc:** M4 (nội dung chính xác), M1 (ngữ cảnh)

**Acceptance criteria:** 3 NPC giữ persona nhất quán, dialogue không sai fact, tạo được ‘hook’ dẫn sang node khác

**4.2 Tier 2 — MVP Supporting**

**M6 — Director Lite**

**Vai trò:** Đạo diễn (rút gọn)

**Mục đích.** Quyết định frontier node nào gợi ý tiếp theo cho người chơi, tạo cảm giác trải nghiệm được cá nhân hóa.

**Features chính:**

- Frontier ranking — chọn node gợi mời dựa trên interest

- Rule-based + simple LLM routing (CHƯA cần full ReAct)

- Điều phối agent: khi nào gọi Scholar, khi nào Narrator

**Use cases:**

- “Nên khám phá gì tiếp theo?” → gợi ý cá nhân hóa

- Quyết định fog-of-war mở hướng nào

**Tech:** Rule engine + Claude Sonnet làm router. Nâng lên ReAct loop ở giai đoạn sau.

**Phụ thuộc:** M7 (player state), M1 (KG structure)

**Acceptance criteria:** Gợi ý frontier khác nhau cho 2 player có lịch sử khác nhau

**M7 — Player State (DS Lite)**

**Vai trò:** Trí nhớ người chơi

**Mục đích.** Theo dõi trạng thái và hành vi người chơi để cá nhân hóa và làm input cho Director.

**Features chính:**

- Track discovered nodes/edges

- Time-on-node, tap depth, re-visit frequency

- Interest inference đơn giản (rule-based, CHƯA cần IRT/CF)

- Mastery estimate thô

**Use cases:**

- Lưu tiến trình khám phá

- Suy ra player thích mảng nào

- Cấp tín hiệu cho Director gợi ý

**Tech:** Event log + aggregation đơn giản. Nâng lên IRT/collaborative filtering sau.

**Phụ thuộc:** M12 (user identity), M11 (event stream)

**Acceptance criteria:** Phân biệt được interest profile của 2 player, lưu/load chính xác

**M8 — Onboarding / Hook**

**Vai trò:** 5 phút đầu sống còn

**Mục đích.** Quyết định người chơi mới ở lại hay rời đi. Hook bằng curiosity gap, không bằng ‘hãy học văn hóa’.

**Features chính:**

- Câu hỏi ngữ cảnh (“hôm nay bạn đang nghĩ gì”)

- Curiosity hook đầu tiên theo profile

- Cold-start: chọn điểm vào phù hợp

- Mode switch (cho mình / cho bé)

**Use cases:**

- 3 luồng Linh/Khoa/Hà — mỗi profile một hook khác

- Đưa người ‘không biết gì’ tới aha moment đầu tiên trong 5 phút

**Tech:** Flow logic + curated hook content. A/B test được.

**Phụ thuộc:** M3 (dẫn vào map), M2 (nội dung hook)

**Acceptance criteria:** Người chơi mới đạt aha moment đầu tiên \< 5 phút (đo bằng M11)

**M9 — Guard Agent**

**Vai trò:** Người gác cổng độ chính xác

**Mục đích.** Fact-check mọi output trước khi tới người dùng. Cực kỳ quan trọng vì sai sót văn hóa sẽ bị chuyên gia bắt lỗi ngay trong demo.

**Features chính:**

- Fact-check output Scholar/Narrator đối chiếu KG

- Flag anachronism (sai niên đại)

- Phát hiện hallucination

- Citation verification

**Use cases:**

- Chặn NPC nói sai về niên đại trang phục

- Đảm bảo Scholar không bịa điển tích

- Verify trước khi hiển thị

**Tech:** Claude Haiku (nhanh, rẻ) chạy song song. Đối chiếu claim với KG.

**Phụ thuộc:** M1 (ground truth), M4 (output cần check)

**Acceptance criteria:** Bắt được ≥ 90% lỗi fact cố tình cài vào test set

**4.3 Ví dụ use case end-to-end: các module phối hợp thế nào**

Hai phần trên mô tả TỪNG module làm gì. Phần này cho thấy chúng phối hợp ra sao trong một luồng người dùng thật — cầu nối giữa ‘kiến trúc’ và ‘trải nghiệm’. Mỗi bước được gắn với các module xử lý phía sau, để team hình dung hệ thống chạy thật, không chỉ là câu chuyện suông.

**Luồng A — Người chơi mới, không quan tâm văn hóa**

**Bối cảnh:** Khoa, 24 tuổi, tải app vì thấy quảng cáo ‘bản đồ kho báu’, tưởng là game RPG. Hoàn toàn không quan tâm văn hóa truyền thống.

**Bước 1 — Vào app:** App không hỏi ‘bạn muốn học gì’ mà hiện bản đồ Việt Nam mờ sương với vài điểm sáng nhấp nháy (Thăng Long, Huế, Hội An). Khoa tap Thăng Long vì gần nhà.

> ⚙ *M8 Onboarding tạo cold-start flow · M12 tạo session · M3 render bản đồ với fog-of-war*

**Bước 2 — Mystery hook:** Hiện dòng chữ: ‘Năm 1010, một người thấy rồng bay lên từ mặt sông — và dời cả kinh đô đến đây. Thật hay bịa?’ Hai nút: Thật / Bịa. Khoa chọn ‘Bịa’.

> ⚙ *M8 chọn hook hợp profile (lịch sử/bí ẩn) · M2 cấp nội dung hook*

**Bước 3 — NPC phản hồi:** Ông lão câu cá ven sông Tô Lịch cười: ‘Bịa hả? Vậy sao thành phố con đang ở tên là Thăng Long — Rồng Bay Lên?’ Khoa bất ngờ, tò mò hỏi tiếp.

> ⚙ *M5 Narrator giữ persona ông lão · gọi M4 Scholar lấy fact (chiếu dời đô 1010) · M9 Guard verify không sai niên đại*

**Bước 4 — Khám phá, fog sáng lên:** Khoa tap khám phá node ‘Chiếu dời đô’. Bản đồ Thăng Long mở rộng, các node lân cận sáng dần. Anh thấy mình mới mở 1/47 node của vùng này.

> ⚙ *M3 reveal animation · M1 trả về neighborhood của node vừa mở*

**Bước 5 — Gợi ý cá nhân hóa:** App gợi ý node tiếp theo dựa trên việc Khoa thích yếu tố ‘bí ẩn lịch sử’ hơn ‘văn thơ’ — dẫn anh tới truyền thuyết liên quan thay vì điển tích.

> ⚙ *M7 suy ra interest profile của Khoa · M6 Director rank frontier node theo interest đó*

**Đằng sau toàn bộ luồng:** M11 Analytics đo từng bước — Khoa đạt aha moment đầu (‘ồ, tên thành phố mình ở bắt nguồn từ đó’) ở phút thứ 3. Đây chính là chỉ số ‘time to first aha’ định nghĩa thành công.

**Luồng B — Học sinh ôn thi (core loop sâu, đủ 12 module)**

**Bối cảnh:** Mai, 17 tuổi, mở app vì cần hiểu Truyện Kiều để thi. Đây là luồng ‘Tố Nga’ — vertical slice của POC.

**Bước 1 — Tap câu Kiều:** Mai tap câu ‘Đầu lòng hai ả tố nga’ trên bản đồ cụm Truyện Kiều.

> ⚙ *M3 bắt sự kiện tap · M1 lấy node Verse + neighborhood*

**Bước 2 — Giải thích vừa tầm:** Scholar giải thích ‘tố nga’ = người con gái đẹp, truy về Hằng Nga. Vì Mai chưa biết chữ Hán, phần giải thích dùng tiếng Việt đơn giản, không hiện Hán văn gốc.

> ⚙ *M4 Scholar + M2 RAG lấy nội dung 3 lớp · M7 cho biết Mai ở level cơ bản → chọn lớp dễ · M9 Guard verify citation*

**Bước 3 — Aha moment:** Bản đồ reveal: điển này còn được Hồ Xuân Hương dùng — nhưng MỈA MAI! Edge giữa Kiều và Xuân Hương sáng lên, cụm ‘mỹ nhân trong thơ Nôm’ bừng sáng.

> ⚙ *M1 path-finding tìm kết nối Tố Nga → Hồ Xuân Hương · M3 animation reveal cluster*

**Bước 4 — NPC dẫn sâu:** NPC ‘cô thư sinh’: ‘Chị Xuân Hương ghê lắm, dùng điển mà như lật ngược nghĩa. Muốn nghe không?’ — dẫn Mai khám phá tiếp một cách tự nhiên.

> ⚙ *M5 Narrator tạo hook dẫn sang node mới · M6 Director quyết định hướng khám phá tiếp*

**Bước 5 — (MVP mở rộng) Sáng tạo:** Mai cảm hứng, viết một đoạn visual novel ‘Nếu Kiều gặp Xuân Hương’. (Tính năng này thuộc Creation Layer — deferred khỏi POC, là hướng mở rộng sau MVP.)

> ⚙ *Creation Studio — ngoài phạm vi 12 module hiện tại, ghi nhận cho lộ trình tương lai*

> **Điều luồng này chứng minh**
>
> Cùng một kiến trúc 12 module phục vụ được cả người ‘không quan tâm’ (Khoa) lẫn người ‘có mục tiêu rõ’ (Mai), bằng cách Director (M6) + Player State (M7) điều chỉnh trải nghiệm. Đây là lý do hệ thống không cần xây riêng cho từng đối tượng.

**4.4 Thư viện use case xuyên các mảng văn hóa**

Hai luồng trên đều xoay quanh điển tích/Truyện Kiều. Câu hỏi tự nhiên: hệ thống có chỉ chạy được với một mảng, hay tổng quát? Bảng dưới minh họa 6 use case trải nhiều mảng văn hóa — cho thấy KG schema, edge vocabulary, và 12 module đều TỔNG QUÁT, không bị khóa vào Truyện Kiều.

> **Rào chắn scope — đọc kỹ trước khi trình bày**
>
> Các use case dưới đây MINH HỌA tính tổng quát của kiến trúc. Chúng KHÔNG phải scope của POC. POC vẫn chỉ build MỘT mảng (điển tích/Truyện Kiều) cho thật sâu. Các mảng còn lại là lộ trình mở rộng sau khi POC chứng minh concept — thêm mảng = thêm dữ liệu vào KG, không phải xây lại hệ thống.

| **Mảng** | **Điểm vào (quen thuộc)** | **Aha edge — kết nối bất ngờ** | **Module nổi bật** | **Giai đoạn** |
|----|----|----|----|----|
| Điển tích văn học | ‘Đầu lòng hai ả tố nga’ | Hồ Xuân Hương dùng cùng điển nhưng MỈA MAI (ALSO_USED_BY + CONTRASTS) | M1-M5 | POC |
| Ẩm thực & vũ trụ quan | Bánh chưng ngày Tết | ‘Trời tròn đất vuông’ → hoa văn trống đồng Đông Sơn 2000 năm trước (SYMBOLIZES) | M1, M5 | Post-MVP |
| Thần thoại nguồn gốc | ‘Con Rồng cháu Tiên’ | Rồng (nước) + Tiên (núi) = motif hợp nhất miền núi-biển, lặp trong nhiều truyền thuyết | M1, M4 | Post-MVP |
| Lễ hội | Hội Gióng | Thánh Gióng → cụm Tứ Bất Tử → tín ngưỡng anh hùng chống ngoại xâm (path-finding + geo) | M1, M3 | Post-MVP |
| Cổ phục & nghi lễ | Áo Nhật Bình | WORN_DURING → hầu đồng → âm nhạc hát văn (cross-domain, multimodal) | M1 + vision | Post-MVP |
| Âm nhạc dân gian | MV pop đang hot | Detect chất liệu xẩm → nghệ nhân gốc → tín ngưỡng thờ Mẫu (real-world hook) | M2, M5, M11 | Post-MVP |

Điều bảng này chứng minh: mọi mảng đều dùng CHUNG 8 node type và edge vocabulary đã định nghĩa ở Phần 2. Mỗi mảng chỉ khác ở dữ liệu nạp vào, không khác ở kiến trúc. Đó là lý do một engine phục vụ được toàn bộ kho tàng văn hóa — và là luận điểm mạnh nhất về khả năng mở rộng khi trình bày với team.

**5. Build plan & Roadmap**

**5.1 Thứ tự build (đảm bảo mỗi tuần có thứ ‘chạy được’)**

1.  **Tuần 1:** M10 + M1 + M2 — nạp 50 node Kiều, KG query được, RAG trả nội dung. Test qua terminal.

2.  **Tuần 2:** M4 — Scholar agent trả lời có citation. Test qua API.

3.  **Tuần 3-4:** M3 — Discovery Map UI. Đây là lúc ‘thành game’. Kết nối KG + Scholar.

4.  **Tuần 5:** M5 + M9 + M11 — NPC biến giải thích thành đối thoại; Guard chống sai; Analytics đo lường.

5.  **Tuần 6:** Polish luồng Tố Nga end-to-end, chuẩn bị demo POC.

Các module M6 (Director), M7 (Player State), M8 (Onboarding), M12 (User/Session) thuộc giai đoạn MVP, sau khi POC đã chứng minh concept.

**5.2 Sơ đồ roadmap**

<img src="assets-dacta/media/e0919ce7ad402a5c2941b899ce80c81b9ab356c4.png" style="width:6.25in;height:2.96875in" />

*Hình 4. Roadmap 6 tuần POC (vertical slice) + giai đoạn MVP. M10 (cam) chạy sớm nhất vì là nguồn dữ liệu.*

**5.3 Định nghĩa ‘POC thành công’**

> **Tiêu chí nghiệm thu POC**
>
> Một người dùng mới (chưa biết gì về văn hóa) ngồi xuống, trong vòng 10 phút: (1) được NPC dẫn vào một câu Kiều, (2) hiểu điển Tố Nga qua đối thoại, (3) tự tap khám phá ra kết nối bất ngờ tới Hồ Xuân Hương, (4) thấy fog-of-war sáng lên một cụm mới, và (5) THỐT LÊN ‘ồ, hóa ra thế’. Nếu đo được khoảnh khắc đó qua Analytics — POC thành công.

**6. Chi phí & Hiệu năng vận hành**

Một kiến trúc đẹp vẫn có thể bất khả thi nếu mỗi tương tác đốt quá nhiều tiền hoặc bắt người chơi chờ quá lâu. Phần này phân tích tính khả thi vận hành — câu hỏi đầu tiên team kỹ thuật sẽ đặt ra.

> **Insight cốt lõi**
>
> Phần lớn nội dung văn hóa là TĨNH (giải thích ‘Tố Nga là gì’ không đổi giữa các lần). Chỉ phần CÁ NHÂN HÓA (gợi ý hướng đi, lời thoại NPC, chọn độ sâu) mới cần gọi LLM live. Vì vậy chiến lược cache quyết định toàn bộ bài toán chi phí.

**6.1 Phân tích LLM call mỗi tương tác**

Một tương tác điển hình (người chơi tap một node để khám phá) có thể kích hoạt nhiều agent. Bảng dưới phân tích đâu là call BẮT BUỘC live, đâu là call CACHE ĐƯỢC:

| **Agent** | **Model** | **Live hay cache?** | **Ghi chú** |
|----|----|----|----|
| Scholar (nội dung node) | Sonnet | CACHE | Giải thích node tĩnh — sinh 1 lần, cache vĩnh viễn |
| Director (gợi ý hướng) | Sonnet | Live (rẻ) | Lite version chủ yếu rule-based, ít gọi LLM |
| Narrator (lời NPC) | Mini/fine-tuned | Live | Cá nhân hóa nhẹ; model nhỏ nên rẻ |
| Guard (verify) | Haiku | Chủ yếu cache | Verify content tĩnh 1 lần; chỉ check live phần sinh mới |

**Kết quả:** với cache đúng cách, một tương tác trung bình chỉ tốn 1-2 LLM call live (chủ yếu model nhỏ/rẻ), thay vì 3-4 call full Sonnet như cách làm ngây thơ. Đây là khác biệt 5-10 lần về chi phí.

**6.2 Chiến lược cache**

- **Pre-compute nội dung node:** toàn bộ giải thích Scholar cho 50-500 node được sinh sẵn và verify sẵn (Guard) ngay khi nạp KG — chạy 1 lần offline, không tốn gì khi người chơi tương tác.

- **Cache theo node, không theo user:** nội dung tĩnh dùng chung cho mọi người; chỉ lớp cá nhân hóa mỏng (độ sâu, lời NPC) mới sinh riêng.

- **Pre-fetch node lân cận:** khi người chơi ở một node, pre-load nội dung các frontier node khả năng cao họ sẽ tap tiếp — phản hồi tức thì khi tap.

- **Prompt caching:** phần system prompt + KG context dùng lại nhiều lần được cache ở tầng API để giảm token tính phí.

**6.3 Latency budget**

Mục tiêu: phản hồi cảm nhận được dưới ~2 giây mỗi tương tác. Cách đạt:

- **Cache hit = tức thì:** nội dung node đã pre-compute trả về ngay, không gọi LLM.

- **Chạy song song, không tuần tự:** khi cần sinh live, Narrator và retrieval chạy đồng thời thay vì xếp hàng — tránh cộng dồn 4 agent thành 8 giây.

- **Streaming:** trả lời stream từng phần để người chơi thấy phản hồi bắt đầu ngay, không chờ trọn vẹn.

- **Guard async:** với content tĩnh đã verify sẵn, Guard không nằm trên đường tới hạn (critical path); chỉ chặn khi sinh nội dung mới.

**6.4 Ước tính chi phí (thô)**

Mô hình chi phí phụ thuộc số tương tác active, không phải số người dùng. Vì nội dung tĩnh được cache, chi phí biến đổi chủ yếu đến từ các call cá nhân hóa nhỏ.

| **Hạng mục** | **Chi phí một lần / cố định** | **Chi phí biến đổi** |
|----|----|----|
| Pre-compute KG (50-500 node) | Sinh + verify nội dung: chạy 1 lần, chi phí nhỏ (vài trăm call Sonnet) | 0 — không phát sinh lại |
| Tương tác người chơi | 0 | 1-2 call model nhỏ/tương tác — chi phí thấp nhờ cache |
| Hạ tầng (POC) | Vector store + graph in-memory: gần như miễn phí ở quy mô nhỏ | Tăng dần khi scale |

> **Lưu ý về con số**
>
> Đây là phân tích cấu trúc chi phí, không phải báo giá. Đơn giá token thay đổi theo thời điểm và nhà cung cấp — cần verify giá hiện hành khi lập ngân sách chi tiết. Điểm quan trọng để trình bày: kiến trúc này KIỂM SOÁT ĐƯỢC chi phí nhờ cache, không phải mô hình ‘đốt tiền mỗi lần tap’.

**6.5 Hiệu năng Knowledge Graph**

KG cần trả lời nhanh hai loại query: neighborhood (node lân cận) và path-finding (đường giữa 2 node). Ngưỡng chuyển đổi công nghệ:

| **Quy mô / điều kiện** | **Công nghệ** | **Hiệu năng kỳ vọng** |
|----|----|----|
| POC: ≤ vài nghìn node, 1 demo | networkx in-memory | Query sub-ms đến vài ms; quá đủ |
| MVP: nhiều user đồng thời | Neo4j / Memgraph + service layer | Cần graph DB thật cho concurrency, không chỉ vì số node |
| Scale: 10k+ node, traffic cao | Neo4j cluster + cache layer | Path-finding cần index + giới hạn độ sâu traversal |

**Lưu ý quan trọng:** ngưỡng chuyển từ networkx sang graph DB chủ yếu do CONCURRENCY (nhiều người dùng cùng lúc) và persistence, không chỉ do số lượng node. POC một-demo dùng networkx hoàn toàn ổn; ngay khi có nhiều user thật thì cần graph DB.

**7. Bản MVP đem lại gì cho người dùng**

POC chứng minh concept với team và nhà đầu tư. Nhưng MVP phải trả lời câu hỏi khác: người dùng thật nhận được gì, và tại sao họ quay lại? Phần này mô tả giá trị cụ thể — không phải tính năng, mà là thứ người dùng thực sự cầm về.

> **Giá trị cốt lõi — một câu**
>
> MVP biến văn hóa truyền thống từ ‘thứ phải học’ thành ‘thứ thú vị để khám phá’ — nơi mỗi người tự vẽ nên bản đồ tri thức của riêng mình và liên tục gặp khoảnh khắc ‘ồ, hóa ra thế’.

**6.1 Giá trị theo từng nhóm người dùng**

MVP không phục vụ một đối tượng chung chung. Mỗi nhóm vào với động cơ khác nhau và nhận về giá trị khác nhau:

| **Nhóm người dùng** | **Vào app vì** | **MVP đem lại** |
|----|----|----|
| Học sinh ôn thi Văn | Cần hiểu Truyện Kiều, điển tích để làm bài | Hiểu SÂU thay vì học vẹt: biết tại sao Nguyễn Du chọn điển này, cách nó được dùng khác nhau — nhớ lâu vì tự khám phá |
| Gen Z tò mò | Thấy MV/cổ phục đẹp, muốn hiểu gốc rễ | Truy nguồn từ thứ hiện đại về cội nguồn dân gian; cảm giác ‘văn hóa này là của mình’, không phải ‘của các cụ’ |
| Phụ huynh có con nhỏ | Tìm nội dung tiếng Việt thay YouTube Kids | Truyện cổ tích tương tác, an toàn, đúng văn hóa; con học mà như chơi, bố mẹ cũng vỡ ra nhiều điều |
| Người yêu văn hóa | Muốn đào sâu một mảng yêu thích | Khám phá không giới hạn theo chiều sâu; bản đồ cá nhân phản ánh hành trình riêng, đáng tự hào để chia sẻ |
| Giáo viên / nhà nghiên cứu | Tìm công cụ dạy/tra cứu liên kết | Mạng lưới điển tích có citation, dị bản, kết nối liên văn bản — thứ sách giấy không làm được |

**6.2 Trải nghiệm cụ thể MVP cung cấp**

So với POC (một luồng Tố Nga), MVP mở rộng thành một trải nghiệm vài giờ chơi với những gì người dùng thực sự làm được:

- **Onboarding cá nhân hóa:** trong 5 phút đầu, người mới — dù không quan tâm văn hóa — được dẫn tới khoảnh khắc ‘aha’ đầu tiên qua một hook hợp với họ (đồ ăn, lịch sử, truyện cho con...).

- **Bản đồ tri thức cá nhân:** mỗi người sở hữu một bản đồ riêng, sáng dần theo hành trình khám phá, không ai giống ai — và chia sẻ được như một dạng thể hiện bản thân.

- **NPC kể chuyện sống động:** thay vì đọc đoạn văn khô khan, người dùng trò chuyện với các nhân vật có cá tính dẫn dắt khám phá tự nhiên.

- **Khám phá cross-domain:** đủ nội dung để đi từ một câu Kiều sang điển tích, sang cổ phục, sang âm nhạc dân gian — thấy văn hóa là một mạng lưới liền mạch.

- **Giải thích đáng tin:** mọi nội dung có nguồn gốc rõ ràng, được kiểm chứng — người dùng tin tưởng để dùng cho học tập, nghiên cứu thật.

**6.3 Tại sao người dùng quay lại**

Giá trị một lần thì dễ; giữ chân mới khó. MVP tạo retention qua các cơ chế lành mạnh (không phải streak hay loot box):

| **Cơ chế giữ chân** | **Vì sao hiệu quả** |
|----|----|
| Bản đồ không bao giờ ‘hoàn thành’ | Càng khám phá càng thấy nhiều node mờ ở viền — luôn còn thứ để mở (như Outer Wilds, BotW) |
| Variable-ratio discovery | Không đoán được edge tiếp theo nối gì — mỗi aha moment là một ‘jackpot’ nhỏ, lành mạnh |
| Bản đồ cá nhân tiến hóa | Quay lại để thấy hành trình của mình lớn lên, đẹp hơn, đáng chia sẻ hơn |
| So bản đồ với bạn bè | Thấy edge bạn có mà mình chưa → tò mò ‘ê mày thấy cái này kết nối kiểu gì’ |

**6.4 Giá trị vượt ra ngoài cá nhân**

MVP không chỉ phục vụ người dùng đơn lẻ mà tạo giá trị lan tỏa:

- **Với xã hội:** một thế hệ trẻ tiếp cận văn hóa truyền thống một cách tự nguyện và yêu thích — thay vì né tránh vì thấy khô khan.

- **Với cộng đồng:** văn hóa lan tỏa ngang hàng (peer-to-peer) khi người dùng kể lại, chia sẻ bản đồ, rủ nhau khám phá — không phải tuyên truyền một chiều.

- **Với di sản:** tri thức rời rạc được hệ thống hóa thành mạng lưới có cấu trúc, có nguồn — một tài sản số bền vững.

> **Thước đo thành công MVP**
>
> Không phải số lượng node hay tính năng, mà là: người dùng mới có đạt ‘aha’ đầu tiên trong 5 phút không? Họ có quay lại tuần sau không? Họ có tự nguyện kể cho người khác nghe điều vừa khám phá không? Ba câu hỏi đó định nghĩa MVP thành công.

**8. Rủi ro & lưu ý triển khai**

| **Rủi ro** | **Hệ quả** | **Giảm thiểu** |
|----|----|----|
| KG quá rộng quá sớm | Edge thưa, ít aha moment, tốn công nhập liệu | Giới hạn 50 node, ưu tiên density |
| Agent hallucinate về văn hóa | Mất uy tín khi demo cho chuyên gia | M9 Guard bắt buộc; mọi claim có citation |
| Map UI làm nhẹ tay | Demo không ‘wow’, mất linh hồn dự án | Đầu tư M3 nhiều nhất; animation reveal phải đẹp |
| Bỏ qua NPC (M5) | Sản phẩm thành wiki có graph, không phải game | M5 là bắt buộc POC, không deferrable |
| Không đo lường (thiếu M11) | Không biết ‘magic’ có hoạt động không | M11 vào sớm, đo ‘time to first aha’ |
| Phụ thuộc chuyên gia văn hóa | Nghẽn ở khâu kiểm chứng nội dung | Có cộng tác viên chuyên môn từ tuần 1 |

> **Tóm lại**
>
> 12 module (9 cốt lõi + 3 hạ tầng), một Knowledge Graph ‘nhỏ mà dày’ quanh Truyện Kiều, và một vertical slice (luồng Tố Nga) làm thật tốt. Đó là tất cả những gì POC cần để chứng minh: văn hóa Việt Nam, khi được tổ chức thành bản đồ khám phá, có thể khiến bất kỳ ai — kể cả người không quan tâm — phải thốt lên ‘ồ, hóa ra thế’.

─── Hết tài liệu ───
