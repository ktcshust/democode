**HÀNH TRÌNH KHO BÁU**

────────────

Nền tảng AI truyền cảm hứng văn hóa truyền thống Việt Nam cho thế hệ trẻ

Kiến trúc game + AI Agent + RAG + Data Science

Tài liệu chiến lược kỹ thuật

Phiên bản 1.0 — Tháng 4/2026

**TÀI LIỆU NỘI BỘ — KHÔNG PHÁT TÁN**

**1. Tầm nhìn dự án**

> **Một dòng tóm tắt**
>
> Xây dựng nền tảng game-hóa kết hợp AI Agent, RAG, Knowledge Graph và Data Science để biến kho tàng văn hóa truyền thống Việt Nam thành hành trình khám phá tương tác, nơi người trẻ tự khám phá, kết nối, và sáng tạo từ chất liệu văn hóa dân gian.

**1.1 Bối cảnh và vấn đề**

Văn hóa truyền thống Việt Nam đang đối mặt với một nghịch lý: nhu cầu tìm về bản sắc của giới trẻ đang tăng mạnh (làn sóng cổ phục, indie game sử Việt, MV ca nhạc dùng chất liệu dân gian), nhưng nguồn tri thức văn hóa lại nằm rải rác, khô khan, và khó tiếp cận. Các bạn trẻ không thiếu thông tin — họ thiếu lý do để quan tâm và công cụ để sáng tạo.

Phần lớn các giải pháp hiện tại (website tra cứu, app từ điển, chatbot) tiếp cận văn hóa như một kho dữ liệu tĩnh cần “bảo tồn”. Cách tiếp cận này thất bại với thế hệ trẻ vì nó biến văn hóa thành bài giảng, không phải trải nghiệm.

**1.2 Giải pháp đề xuất**

Dự án “Hành Trình Kho Báu” đề xuất một cách tiếp cận hoàn toàn khác: xây dựng một nền tảng trải nghiệm văn hóa tương tác, lấy cảm hứng từ game design, vận hành bởi AI, nơi:

- **Văn hóa là thế giới game:** tri thức văn hóa được tổ chức thành bản đồ khám phá với cơ chế fog-of-war, mỗi khám phá mở ra vùng mới.

- **AI là người dẫn đường:** multi-agent system gồm Director, Scholar, Narrator, Tutor, Guard phối hợp tạo trải nghiệm cá nhân hóa.

- **Data Science là bộ não:** player modeling, recommendation, cultural analytics tạo ra insight mới cho cả người dùng lẫn nhà nghiên cứu.

- **Người chơi là đồng sáng tạo:** creation tools cho phép tạo visual novel, game asset, nội dung mới từ chất liệu văn hóa đã học.

**1.3 Triết lý thiết kế cốt lõi**

> **North Star Design Principle**
>
> Phần thưởng của việc khám phá văn hóa phải là bản thân văn hóa, không phải điểm số bên ngoài. Mọi feature phải phục vụ cảm giác: mở bản đồ → thấy kết nối → thấy kho báu.

Ba nguyên tắc chi phối mọi quyết định thiết kế:

1.  **Discovery over instruction:** người chơi tự khám phá, không bị giảng bài. Học qua osmosis, không qua quiz.

2.  **Connection over collection:** giá trị nằm ở edge (kết nối giữa các tri thức), không phải node (số lượng tri thức biết).

3.  **Creation over consumption:** đỉnh cao của trải nghiệm là khi người chơi tạo ra thứ mới từ chất liệu đã học.

**2. Kiến trúc hệ thống 5 tầng**

Hệ thống được thiết kế theo 5 tầng, mỗi tầng độc lập nhưng kết nối, có thể ship riêng từng tầng. Dữ liệu chảy từ dưới lên, feedback loop chảy từ trên xuống.

| **Tầng** | **Tên** | **Chức năng** | **Công nghệ chính** |
|----|----|----|----|
| 5 | Sáng tạo (Creation) | Người chơi tạo nội dung mới, đóng góp ngược vào hệ sinh thái | Visual novel engine, UGC pipeline, community gallery |
| 4 | Trải nghiệm (Experience) | Discovery loop, narrative, fog-of-war, bản đồ cá nhân | React + D3 (KG viz), Mapbox GL, quest engine |
| 3 | Trí tuệ (AI Agents) | Multi-agent orchestration, student modeling, adaptive teaching | LangGraph, Claude Sonnet/Haiku, FPT.AI TTS |
| 2 | Tri thức (Knowledge) | Cultural KG, multimodal RAG, hybrid retrieval | Neo4j, Qdrant, multilingual-e5-large |
| 1 | Nền tảng (Foundation) | Data pipeline, analytics, model training, living archive | VietOCR, CLIP fine-tune, Flux LoRA |

**2.1 Tầng 1 — Nền tảng dữ liệu (Foundation)**

Đây là tầng tốn nhiều effort nhất (ước tính 60–70% thời gian giai đoạn đầu) và quyết định chất lượng toàn bộ hệ thống. Dữ liệu văn hóa Việt Nam có đặc thù: rời rạc, đa phương ngữ, nhiều dị bản, nặng ngữ cảnh, phần lớn chưa số hóa.

**Data ingestion pipeline**

- **OCR tiếng Việt (Quốc ngữ):** VietOCR cho bản scan sách, Claude Vision cho tài liệu phức tạp có bảng biểu.

- **OCR Hán-Nôm:** NomNaOCR (của nhóm Nomfoundation) cho văn bản cổ, kết hợp manual verification bởi chuyên gia.

- **Audio/Video:** Whisper large-v3 cho transcription tiếng Việt, domain-tuned NER cho thuật ngữ chuyên ngành (tên làn điệu, nghi lễ).

- **Structured extraction:** LLM-assisted extraction từ văn bản thô sang schema KG (entity + relation triples).

**Living Archive — Bảo tồn tri thức nghệ nhân**

Component đặc biệt quan trọng và cấp thiết: ghi nhận tri thức từ các nghệ nhân cao tuổi (ca trù, xẩm, hát văn, kể khan) trước khi quá muộn. Pipeline: ghi hình dài hạn → transcribe + structure → AI-assisted follow-up interview → build digital twin agent.

Yêu cầu đạo đức bắt buộc: nghệ nhân là chủ sở hữu dữ liệu và digital twin; twin được label rõ là AI; gia đình có quyền điều chỉnh/xóa sau khi nghệ nhân mất.

**2.2 Tầng 2 — Tri thức (Knowledge Graph + RAG)**

**Knowledge Graph schema**

KG là xương sống của toàn bộ game. Mỗi node trong game là một entity, mỗi edge là một “aha moment” tiềm năng. Schema bao gồm:

| **Entity** | **Ví dụ** | **Attributes chính** |
|----|----|----|
| Literary Work | Truyện Kiều, ca dao Bắc Bộ | Bản gốc Hán/Nôm/Quốc ngữ, dị bản, tác giả, thời kỳ, vùng miền |
| Điển tích | Tố Nga, Tầm Dương | Nguồn gốc Hán, nghĩa gốc, nghĩa phái sinh VN, tác phẩm sử dụng |
| Trang phục | Áo Nhật Bình, Giao Lĩnh | Triều đại, giới tính, tầng lớp, nghi lễ, hoa văn, chất liệu |
| Lễ hội | Hội Gióng, Hội Lim | Thời gian âm lịch, địa điểm, nghi thức, nhân vật thờ |
| Nhân vật | Nguyễn Du, Hà Thị Cầu | Vai trò (tác giả/nghệ nhân/thần), thời kỳ, vùng, tác phẩm liên quan |
| Địa điểm | Hoàng thành Thăng Long | Tọa độ, vùng văn hóa, di tích, sự kiện gắn liền |
| Thời kỳ | Lê Trung Hưng, Nguyễn | Niên đại, sự kiện lịch sử, đặc trưng văn hóa |
| Âm nhạc | Xẩm chợ, Ca trù | Làn điệu, bài bản, nhạc cụ, phong cách biểu diễn |

**Edge types — “Từ vựng kết nối”**

Các edge type được thiết kế để mỗi traversal đều tiềm ẩn một “aha moment”:

- **Quan hệ nguồn gốc:** DERIVED_FROM, VARIANT_OF, INSPIRED_BY, EVOLVED_INTO

- **Quan hệ ngữ cảnh:** USED_IN, PERFORMED_AT, WORN_DURING, WORSHIPPED_AT

- **Quan hệ ý nghĩa:** SYMBOLIZES, CONTRASTS, ALLUDES_TO, MODERNIZED_AS

**Hybrid Retrieval**

Kết hợp BM25 (lexical search cho từ cổ, từ Hán-Việt) với semantic search (multilingual-e5-large embeddings) qua Qdrant. Router LLM quyết định dùng KG query hay vector search tùy loại câu hỏi: câu hỏi có cấu trúc (“khi nào”, “ở đâu”) → graph query; câu hỏi mô tả (“nghi thức rước kiệu diễn ra thế nào”) → vector RAG.

**2.3 Tầng 3 — Trí tuệ (AI Agent System)**

Đây là “bộ não” của game, biến kho dữ liệu tĩnh thành trải nghiệm sống động. Hệ thống gồm 4 agent chuyên biệt dưới sự điều phối của Director agent:

| **Agent** | **Chức năng** | **Khi nào chạy** | **Model** |
|----|----|----|----|
| Director | Đạo diễn trải nghiệm: đọc player model, quyết định node nào gợi mở tiếp, NPC nào xuất hiện, quest nào trigger | Mỗi khi player tương tác | Claude Sonnet |
| Scholar | Tra cứu KG, cross-reference dị bản, truy nguyên điển tích, verify sử liệu | Khi player đặt câu hỏi hoặc Narrator cần fact | Claude Sonnet + RAG |
| Narrator | Kể chuyện NPC, tạo quest động, dẫn dắt narrative, phản hồi in-world | Khi player tương tác với NPC hoặc vào vùng mới | GPT-4o-mini fine-tuned |
| Tutor | Đánh giá mức hiểu, Socratic dialogue, gợi ý khám phá, adaptive difficulty | Khi player sa vào vùng phức tạp hoặc request giải thích | Claude Sonnet |
| Guard | Fact-check mọi output, chặn anachronism, phát hiện hallucination, enforce citation | Luôn chạy song song | Claude Haiku (fast) |

**Director agent — ReAct reasoning loop**

Director sử dụng ReAct pattern (Observe → Think → Act → Reflect) để quyết định trải nghiệm tiếp theo cho mỗi player:

1.  **Observe:** đọc player action + session context + player model state + KG neighborhood data.

2.  **Think:** đánh giá curiosity frontier, tìm node có tiềm năng “aha” cao nhất dựa trên interest vector.

3.  **Act:** dispatch task tới agent phù hợp (Scholar tra cứu, Narrator kể chuyện, Tutor giải thích).

4.  **Reflect:** sau khi player phản hồi, đánh giá engagement, cập nhật player model.

**2.4 Tầng 4 — Trải nghiệm (Experience Engine)**

Tầng này biến output của AI thành trải nghiệm game thực sự. Bốn component chính:

**A. Fog-of-war Map (bản đồ tri thức cá nhân)**

Mỗi player có một bản đồ riêng, phản ánh hành trình khám phá cá nhân. Nodes đã khám phá hiện sáng rõ, nodes chưa khám phá nhấp nháy mờ ở vùng biên (gợi mời). Khi player hiểu được kết nối giữa hai nodes, edge giữa chúng sáng lên — đây là khoảnh khắc “aha” mà bạn kia mô tả: “mở khóa được nhiều bản đồ và thấy nó link insight với nhau”.

Visualization dùng D3.js force-directed graph, với physics simulation giữ layout tự nhiên. Nodes có gravity nhẹ theo cluster chủ đề.

**B. NPC Agents (nhân vật sống)**

NPC không phải chatbot chung chung — mỗi NPC là một agent có persona, background, và knowledge scope riêng. Ví dụ: cụ nghệ nhân xẩm chỉ biết chuyện Hà Nội đầu thế kỷ 20; sĩ tử thời Lê chỉ dùng từ vựng phù hợp thời kỳ; thị nữ cung đình Huế biết tường tận lễ nghi triều Nguyễn nhưng không biết chuyện ngoài cung.

**C. Quest Engine (nhiệm vụ ngữ cảnh)**

Quest không phải “trả lời 10 câu hỏi” mà là nhiệm vụ narrative tự nhiên. Ví dụ: “Phát hiện tại sao bức tranh Đông Hồ này lại có motif giống hoa văn trên áo Nhật Bình” — player phải traverse KG, nói chuyện với NPC nghệ nhân tranh, NPC thợ thêu, rồi tự ghép lại insight.

**D. Bản đồ cá nhân (Identity Map)**

Một visualization đẹp thể hiện hành trình khám phá riêng của mỗi player — không ai giống ai. Bạn đi sâu vào xẩm, bạn kia đi sâu vào cổ phục — hai bản đồ khác nhau, đều đẹp. Chia sẻ bản đồ trên social media trở thành identity expression.

**2.5 Tầng 5 — Sáng tạo (Creation Layer)**

Đỉnh cao của trải nghiệm: player tạo ra nội dung mới từ chất liệu đã học. Tất cả generation đều grounded trong corpus văn hóa Việt đã verify — AI kéo spec từ KB, không generate bừa.

- **Visual Novel Studio:** tạo truyện tương tác có nhân vật, bối cảnh, trang phục đúng chuẩn sử.

- **Game Asset Studio:** thiết kế nhân vật, cổ phục, kiến trúc có AI assist + KB verify.

- **Community Gallery:** chia sẻ tác phẩm, người khác chơi/khám phá tiếp — UGC loop.

**3. Data Science Engine**

Data Science không chỉ phục vụ recommendation mà tạo ra tri thức mới — đây là lớp tạo giá trị học thuật thực sự, phân biệt dự án này với chatbot tra cứu thông thường.

**3.1 Offline DS (Batch Analysis — Cultural Insight)**

| **Phân tích** | **Mô tả** | **Giá trị output** |
|----|----|----|
| Festival clustering | Vector hóa lễ hội theo features (nghi thức, đối tượng thờ, vật phẩm cúng) rồi clustering | Phát hiện “họ lễ hội” có liên hệ văn hóa chưa được hệ thống hóa |
| Stylometric analysis | Phân tích “dấu vân tay” điển cố của từng tác giả: chọn điển nào, biến nghĩa ra sao | Authorship attribution cho bài thơ Nôm khuyết danh; publishable research |
| Motif lineage | Multimodal embedding detect motif xuyên media (text, audio, visual) qua thời gian | Trace dòng chảy từ ca dao → thơ Nôm → MV pop hiện đại |
| Semantic drift | Embedding điển tích theo từng thời kỳ, đo dịch chuyển ngữ nghĩa | Quantify cách điển “Tầm Dương” biến nghĩa từ Bạch Cư Dị đến nhạc Trịnh |
| Extinction risk | Mô hình dự đoán nguy cơ mai một cho lễ hội/nghệ thuật truyền thống | Score ưu tiên bảo tồn cho Cục Di sản; features: số nghệ nhân, độ tuổi, tần suất |
| Hoa văn CV | Segment motif trên vải/gốm, so sánh style qua triều đại | Phát hiện lineage of motifs: rồng Lý → rồng Trần → rồng Nguyễn, quantify bằng features |
| Geospatial analysis | Map lễ hội/tín ngưỡng theo tọa độ + features | Phát hiện “hành lang văn hóa”: vành đai thờ Tản Viên quanh Ba Vì |

**3.2 Online DS (Real-time, Per Player)**

Chạy mỗi khi player tương tác, cung cấp input cho Director agent:

| **Model** | **Cách hoạt động** | **Feed vào agent nào** |
|----|----|----|
| Mastery Map | IRT (Item Response Theory) model ước lượng mức hiểu từng node KG, cập nhật sau mỗi tương tác | Tutor (điều chỉnh độ sâu), Director (tránh lặp) |
| Interest Vector | Implicit feedback: thời gian dừng, tap depth, re-visit frequency → multi-dimensional interest profile | Director (chọn hướng khám phá), Narrator (chọn NPC) |
| Curiosity Frontier | Predict node nào player sắp tò mò: lân cận của mastered nodes + high interest direction | Director (gợi mời fog-of-war), Quest Engine (tạo nhiệm vụ) |
| Engagement Style | Classification: visual learner / reader / explorer / social → điều chỉnh format trải nghiệm | Narrator (kể vs show), Tutor (Socratic vs explanatory) |
| Next-Best-Node | Collaborative filtering + KG structure: player giống bạn thích gì tiếp theo? | Director (recommendation chính) |

> **DS → Agent handoff example**
>
> Mastery cao ở “ca dao Bắc Bộ” + Interest thấp ở “cổ phục” → Director gợi connection giữa hai mảng: “Bạn biết câu ca dao ‘Áo dài ai nhuộm tím Huế’ không? Cái ‘áo dài’ ở đây thực ra khác hoàn toàn áo dài hiện đại...” → bridge qua mảng cổ phục tự nhiên.

**4. Game Mechanics chi tiết**

**4.1 Core Game Loop**

Vòng lặp chính gồm 4 pha, lặp vô hạn, mỗi vòng sâu hơn vòng trước:

| **Pha** | **Tên** | **Mô tả** | **Mechanic** |
|----|----|----|----|
| Pha 1 | Chạm (Encounter) | Player gặp một node mới qua scroll bản đồ, NPC gợi chuyện, hoặc app detect motif từ đời thực | Fog-of-war reveal, NPC trigger, real-world hook |
| Pha 2 | Lặn (Deep Dive) | RAG agent giải thích theo level hiểu, simulation cho trải nghiệm immersive, masterclass với digital nghệ nhân | Adaptive content, Socratic dialogue, temporal RAG |
| Pha 3 | Nối (Connection) | KG reveal kết nối bất ngờ — khoảnh khắc “aha”. Fog bật sáng vùng mới. Bản đồ cá nhân mở rộng. | Graph traversal animation, cluster reveal, identity map update |
| Pha 4 | Dệt (Creation) | Player tạo visual novel, thiết kế cổ phục, viết truyện từ chất liệu đã học. Chia sẻ → encounter mới cho người khác. | Creation tools, UGC pipeline, social sharing |

**4.2 Mechanics NÊN dùng**

- **Discovery loop:** phần thưởng là insight, không phải XP. Mỗi khám phá mở ra kết nối bất ngờ.

- **Narrative tension:** đặt player vào tình huống phải dùng kiến thức, không phải quiz.

- **Meaningful collection:** bản đồ cá nhân phản ánh hành trình riêng, shareable như identity expression.

- **Cooperative play:** “Expedition mode” — nhóm 3-5 người giải câu đố văn hóa phức tạp, mỗi người cần chuyên môn khác.

- **UGC loop:** player tạo nội dung → người khác chơi → văn hóa lan tỏa peer-to-peer.

**4.3 Mechanics KHÔNG NÊN dùng**

- **Daily streak / loss aversion:** biến văn hóa thành obligation, tạo anxiety.

- **XP / level system tuyến tính:** ngụ ý “biết nhiều hơn = giỏi hơn”, không đúng với văn hóa.

- **Competitive leaderboard:** khuyến khích speedrun, đọc lướt, ghi nhớ máy móc.

- **Loot box / gacha:** commodify văn hóa thành reward token.

- **Timer pressure:** văn hóa cần slow thinking, không cần đếm ngược.

**5. Ví dụ luồng game chi tiết**

**5.1 Luồng 1: “Từ một câu Kiều đến cả vũ trụ”**

Player: Mai, 17 tuổi, học sinh lớp 12, đang ôn thi Văn. Cô ấy mở app vì cần hiểu Truyện Kiều.

**Bước 1 — Encounter (Chạm):**

Mai mở bản đồ, thấy cluster “Truyện Kiều” sáng rõ ở trung tâm. Các nodes khác mờ ảo xung quanh. Cô tap vào câu “Đầu lòng hai ả tố nga”.

**Bước 2 — Deep Dive (Lặn):**

Scholar agent detect điển tích “tố nga”, truy nguyên: Tố Nga = Hằng Nga (嫦娥) = thần thoại Trung Hoa, chỉ người con gái đẹp lý tưởng. Tutor agent đánh giá Mai chưa biết chữ Hán → giải thích bằng tiếng Việt đơn giản, không dùng Hán văn gốc.

**Bước 3 — Connection (Nối) — “AHA!”:**

KG reveal: “tố nga” xuất hiện trong 47 bài thơ Nôm khác. Nhưng thú vị hơn: Hồ Xuân Hương cũng dùng điển này — nhưng với ý mỉa mai! Fog-of-war bật sáng cluster “mỹ nhân trong thơ Nôm”. Bản đồ Mai mở rộng, edge sáng lên giữa Kiều và Xuân Hương.

**Bước 4 — Deeper Dive (hệ quả):**

Mai tò mò tap vào cluster mới. NPC “cô thư sinh” (agent) kể: “Chị Xuân Hương ghê lắm, dùng điển mà như lật ngược nghĩa. Chị muốn nghe bài thơ chị ấy ‘chửi’ đàn ông bằng điển tích không?” — narrative tự nhiên, không phải bài giảng.

**Bước 5 — Creation (Dệt):**

Mai cảm hứng, dùng Creation Studio viết một đoạn visual novel: “Nếu Thúy Kiều gặp Xuân Hương”. AI assist: gợi ý điển tích phù hợp cho dialogue, verify cổ phục đúng thời kỳ cho nhân vật, generate background đúng chuẩn sử. Mai share lên gallery — bạn cùng lớp chơi thử — vòng loop tiếp tục.

> **Kết quả**
>
> Mai vào app để ôn thi, ra khỏi app đã hiểu sâu hơn bất kỳ bài giảng nào: không chỉ biết “tố nga” nghĩa là gì, mà hiểu TẠI SAO Nguyễn Du chọn điển này, CÁCH nó được dùng khác nhau, và đã TẠO RA nội dung mới từ tri thức đó.

**5.2 Luồng 2: “Từ TikTok đến nghệ nhân”**

Player: Đức, 22 tuổi, sinh viên IT. Không quan tâm văn hóa truyền thống, nhưng vừa xem MV có chất liệu xẩm trên TikTok và thấy hay.

**Bước 1 — Real-world hook:**

Đức mở app, dán link MV. Agent detect motif xẩm trong audio + lyrics. App show: “MV này dùng làn điệu Xẩm Chợ, xuất phát từ Hà Nội đầu thế kỷ 20. Muốn nghe bản gốc không?”

**Bước 2 — Lineage trace:**

KG show dòng chảy: Xẩm Chợ (nghệ nhân gốc Hà Thị Cầu) → revival bởi NSƯT Xuân Hoạch → remix bởi nghệ sĩ đương đại trong MV. Mỗi node là một khoảnh khắc có thể tap vào nghe.

**Bước 3 — Living Archive encounter:**

Đức tap vào node “Hà Thị Cầu”. Digital twin của cụ (xây từ Living Archive) kể chuyện: giọng cụ, cách cụ giải thích tại sao xẩm dùng đàn bầu chứ không phải đàn khác. Đức nghe 20 phút mà không biết mình đang “học”.

**Bước 4 — Cross-domain aha:**

Fog-of-war reveal: xẩm liên hệ tới tín ngưỡng thờ Mẫu → hát văn → lễ hầu đồng → trang phục hầu bóng (cổ phục!). Từ một MV pop, Đức vừa mở ra nguyên mạng lưới tín ngưỡng — âm nhạc dân gian Bắc Bộ.

**Bước 5 — Cooperative quest:**

Đức rủ bạn vào Expedition mode: “Giải mã âm thanh trong lễ hầu đồng.” Mỗi người cần chuyên môn khác: Đức biết về xẩm, bạn kia biết về cổ phục, bạn nữa biết về tín ngưỡng. Ghép lại mới giải được quest. Họ nói chuyện về văn hóa dân gian mà không cringe.

**5.3 Luồng 3: “Tư vấn cổ phục cho đoàn phim” (B2B)**

User: Anh Tùng, họa sĩ thiết kế phục trang cho phim cổ trang, bối cảnh triều Lý.

**Bước 1 — Brief input:**

Tùng nhập: “Phim triều Lý, phân cảnh thiết triều, 15 nhân vật gồm vua, hoàng hậu, 5 văn quan, 5 võ quan, 3 thị vệ.”

**Bước 2 — Agent decomposition:**

Director dispatch tới Scholar: retrieve quy định triều phục Lý từ Đại Việt Sử Ký + Ngàn Năm Áo Mũ. Scholar flag gap: sử liệu không rõ chi tiết ống tay áo võ quan Lý → đề xuất suy luận từ triều Tống đồng thời (giao lưu văn hóa đã được chứng minh). Guard verify: cross-check với Trần Quang Đức.

**Bước 3 — Concept art generation:**

Generative agent: Flux LoRA fine-tuned trên dataset cổ phục Việt + controlnet giữ kết cấu áo → generate concept art cho từng nhân vật. Mỗi ảnh có annotation: phần nào dựa trên sử liệu chắc chắn, phần nào là suy luận.

**Bước 4 — Consistency check:**

Guard agent cross-check toàn bộ 15 nhân vật: màu áo quan theo phẩm trật có đúng hierarchy không, hoa văn có mâu thuẫn niên đại không, phụ kiện có anachronism không. Output: spec sheet + moodboard + danh sách cảnh báo.

**6. MVP Scope và Roadmap**

**6.1 MVP Scope — “Nhỏ mà sâu”**

> **Nguyên tắc scope**
>
> Một người chơi dành 2 giờ khám phá mạng lưới điển tích trong 10 câu Kiều đầu tiên sẽ quay lại, hơn là người lướt qua 8000 lễ hội trong 10 phút.

MVP scope giới hạn nghiêm ngặt để đảm bảo chất lượng:

- **Văn bản:** Truyện Kiều (3254 câu) + 200 bài ca dao kinh điển.

- **Điển tích:** Top 100 điển xuất hiện trong Kiều, có đầy đủ 3 lớp (Hán gốc, dịch nghĩa, cách Nguyễn Du dùng).

- **Cổ phục:** 50 bộ triều Nguyễn (tư liệu phong phú nhất, ảnh gốc có sẵn) + 20 bộ Lê Trung Hưng.

- **Lễ hội:** Top 30 lễ hội cấp quốc gia + UNESCO.

- **Âm nhạc:** 10 làn điệu ca trù + 10 bài xẩm gốc.

**6.2 Roadmap 12 tháng**

| **Giai đoạn** | **Mục tiêu** | **Deliverable** | **Team focus** |
|----|----|----|----|
| Tháng 1–2 | Data foundation | KG schema chuẩn, 200 nodes + edges, OCR pipeline chạy | 2 data engineers + 1 domain expert |
| Tháng 3–4 | RAG + basic agent | Scholar agent + Guard agent hoạt động, hybrid retrieval chạy | 2 ML engineers + 1 backend |
| Tháng 5–6 | Experience prototype | Fog-of-war map + NPC prototype + Director agent v1 | 1 frontend + 1 game designer + 1 ML |
| Tháng 7–8 | Player DS | Player model chạy, Tutor agent adaptive, engagement analytics | 1 data scientist + 1 ML engineer |
| Tháng 9–10 | Content scaling | KG lên 500+ nodes, quest engine, NPC variety | 2 content + 1 domain expert + 1 engineer |
| Tháng 11–12 | Creation + launch | Visual novel studio MVP, community gallery, beta launch | Full team + QA + beta testers |

**6.3 Team tối thiểu**

Ước tính team MVP 6–8 người:

- **2 ML/AI engineers:** agent orchestration, RAG pipeline, model fine-tuning.

- **1 Data scientist:** player modeling, cultural analytics, offline DS.

- **1 Backend engineer:** KG infrastructure, API, real-time pipeline.

- **1 Frontend/Game designer:** KG visualization, UX, game mechanics implementation.

- **1–2 Domain experts:** nhà nghiên cứu văn hóa, kiểm chứng nội dung, kết nối nguồn dữ liệu.

- **1 Content engineer:** data ingestion, OCR, content structuring.

**6.4 Đối tác dữ liệu tiềm năng**

- **Viện Văn học — Viện Hàn lâm KHXH:** corpus văn bản, nghiên cứu điển tích.

- **Nomfoundation / Nomna.org:** corpus Hán-Nôm đã số hóa.

- **Vietnam Centre / Đại Việt Cổ Phong / Ỷ Vân Hiên:** tư liệu cổ phục, phục dựng.

- **Bảo tàng Dân tộc học / Bảo tàng Lịch sử:** hiện vật + metadata.

- **Viện Âm nhạc Quốc gia:** kho audio nghệ nhân.

- **NXB Giáo dục:** partnership phân phối tới trường học.

**7. Kết luận: Tại sao “bây giờ hoặc không bao giờ”**

Dự án này nằm ở giao điểm hiếm có của ba xu hướng đang hội tụ:

1.  **Công nghệ đã sẵn sàng:** LLM đủ mạnh cho agent phức tạp, RAG đã mature, KG tooling hoàn thiện, diffusion model fine-tune được với dataset nhỏ. Hai năm trước, kiến trúc này chưa khả thi.

2.  **Nhu cầu xã hội đang lên:** Gen Z Việt Nam đang tự tìm về bản sắc — không cần ai ép. Làn sóng cổ phục, indie game sử Việt, MV dân gian cho thấy thị trường có thật.

3.  **Thời gian đang cạn:** nghệ nhân cuối cùng của nhiều bộ môn đang mất dần. Mỗi năm trì hoãn Living Archive là mất vĩnh viễn một phần di sản.

> **Tầm nhìn xa nhất**
>
> Khi văn hóa truyền thống không còn là thứ được “bảo tồn” mà trở thành chất liệu sống để thế hệ trẻ sáng tạo mỗi ngày — với AI làm hạ tầng khiến điều đó khả thi — thì đó là khi văn hóa thực sự bất tử. Không phải nằm trong bảo tàng, mà sống trong tác phẩm của thế hệ mới.

─── Hết tài liệu ───
