# Plan — POC "Hành Trình Kho Báu" (vertical slice luồng Tố Nga)

> Nguồn: [md/Dac_Ta_KG_va_9_Module.md](md/Dac_Ta_KG_va_9_Module.md) (§4 đặc tả module, §5 build plan).
> Phạm vi: **chỉ POC** — một luồng Tố Nga làm thật tốt. Việc MVP gom ở §6 để không mất dấu.

## 0. Định nghĩa "POC xong" (Đặc tả §5.3)

Một người **chưa biết gì về văn hóa**, trong ~10 phút: (1) được NPC dẫn vào một câu Kiều →
(2) hiểu điển Tố Nga qua đối thoại → (3) tự tap khám phá kết nối bất ngờ tới Hồ Xuân Hương →
(4) thấy fog-of-war sáng lên một cụm mới → (5) thốt lên "ồ, hóa ra thế", **và đo được khoảnh
khắc đó bằng Analytics**. Đạt được + đo được = POC thành công.

**Chú giải trạng thái:** ✅ xong · 🟡 đang làm · ⬜ chưa làm · 🔒 bị chặn
**Loại việc:** `[code]` · `[nội dung+expert]` · `[frontend]` · `[design]`

> 🔒 **GATE-1 (chất lượng — KHÔNG được bỏ qua):** không demo / không tuyên "POC thành công" khi còn
> mục `CẦN KIỂM CHỨNG` hoặc chưa **100% `verified`** (= **T1.2**). M2/M4 *được build trước* gate, nhưng
> output chỉ *tin được* sau gate. Căn cứ: quality gate §3.3 + rủi ro §8 ("agent hallucinate → mất uy tín
> khi demo cho chuyên gia"). Claude **không tự** đóng gate này (tự verify = tự bịa) — cần chuyên gia thật.

> ⏳ **ĐANG CHỜ (bên ngoài): `ANTHROPIC_API_KEY`** — chưa có key. Vì vậy **M4 (Scholar) đang chạy StubLLM offline**,
> và **M9 (Guard) sắp tới cũng cần key** (Haiku). Khi có key: M4 tự dùng `claude-sonnet-4-6`, **đổi 0 dòng code**
> (chỉ cần đặt biến môi trường `ANTHROPIC_API_KEY` rồi chạy lại). Mọi thứ khác — M1 (KG), M2 (RAG retrieval),
> M3 (bản đồ) — **KHÔNG cần key**.

---

## 1. Đã xong (nền M10 + M1)

- ✅ `[design]` Reconcile schema chuẩn — 8 node type, 13 edge type + ràng buộc endpoint ([poc/SCHEMA.md](poc/SCHEMA.md), [poc/schema/schema.yaml](poc/schema/schema.yaml))
- ✅ `[code]` M10 pipeline: authoring YAML → validate (schema/endpoint/citation/quality gate) → load ([poc/src/validate.py](poc/src/validate.py))
- ✅ `[code]` M1 engine: neighborhood · path-finding · subgraph · export `build/graph.json` ([poc/src/kg.py](poc/src/kg.py))
- ✅ `[nội dung+expert]` Seed đoạn mở đầu + chân dung Kiều (câu 1–30): **45 node / 79 edge**, density 3.51, 2 cụm theme — UC2 tìm đúng aha path Kiều → Tố Nga → Hồ Xuân Hương
- ✅ `[code]` **M2 (RAG)** + **M4 (Scholar)** chạy offline (`poc/src/rag.py`, `poc/src/scholar.py`) — StubLLM, không cần API key; ClaudeLLM (`claude-sonnet-4-6`) cắm sẵn chờ key
- ✅ `[frontend]` **M3 Discovery Map UI** (`poc/web/index.html`) — D3 fog-of-war, aha-edge lóe sáng + toast, pan/zoom/tap, lưu/load localStorage, mở `build/graph_data.js`; **chạy offline** (double-click, D3 vendored)
- ✅ `[code]` **M9 Guard** (`poc/src/guard.py`) — fact-check cấu trúc offline: bắt **5/5 lỗi cố tình = 100%** (node/edge bịa, sai chiều, sai loại), không báo nhầm 5/5 claim đúng, cảnh báo "chưa kiểm chứng"; phần văn xuôi cắm `claude-haiku-4-5` chờ key
- ✅ `[frontend]` **M11 Analytics** — instrument thẳng trong bản đồ M3 (panel 📊): đo **time-to-first-aha** + funnel 3 bước (mở app → khám phá → aha), lưu lịch sử phiên + TTFA trung bình (localStorage). Không cần key.
- ✅ `[code]` **M5 Narrator/NPC** (`poc/src/narrator.py`) — 3 persona giới thiệu node **grounded từ KG** (Guard xác nhận không bịa), curiosity hook ưu tiên aha edge (Tố Nga → Hồ Xuân Hương), né khéo khi ngoài KG; StubLLM offline / `claude-haiku-4-5` chờ key. **→ Tier-1 Core Spine (M1–M5) XONG (offline).**
- ⚠️ Còn nợ: **0/31 node verified**, 2 aha edge `CẦN KIỂM CHỨNG`, cụm "Hồng nhan bạc mệnh" chưa có aha edge → xử lý ở GĐ1

---

## 2. Tổng quan việc còn lại

| Giai đoạn | Module | Trạng thái | Phụ thuộc |
|---|---|---|---|
| GĐ1 | Hoàn thiện M10 + M1 + **M2 (RAG)** | 🟡 (M2 xong offline; T1.2 chờ expert) | — |
| GĐ2 | **M4 Scholar Agent** | 🟡 (offline xong; chờ API key) | M2, M1 |
| GĐ3 | **M3 Discovery Map UI** | 🟡 (UI xong offline; tap mới hiện summary, chưa gọi M4/M5 live) | M1, M4 |
| GĐ4 | **M5 NPC** + **M9 Guard** + **M11 Analytics** | 🟡 (cả 3 xong offline; thoại/văn xuôi M5+M9 chờ key) | M4, M1 |
| GĐ5 | Polish + onboarding nhẹ + demo | ⬜ | tất cả |

---

## 3. Chi tiết theo giai đoạn

### GĐ1 — Hoàn thiện nền dữ liệu (tương ứng "Tuần 1" của doc)

- 🟡 `[nội dung+expert]` **T1.1 — Mở rộng seed lên ~50 node / ~120 edge** (Đặc tả §3.1). *Đã làm:* câu 1–30 (mở đầu + chân dung chị em Kiều) → **45 node / 79 edge**, density 3.51, 2 cụm theme (`kieu_opening.yaml` + `kieu_portrait.yaml`). *Còn:* edge tới ~120 chủ yếu nhờ **Vòng 2 cross-author edges** (cần expert) — cũng là cái cho cụm Hồng nhan bạc mệnh một aha edge. *Mở (cho expert):* "10 câu đầu" hiểu là 10 câu hay trọn đoạn giới thiệu?
- 🔒 `[nội dung+expert]` **T1.2 — Vòng kiểm chứng chuyên gia → đóng GATE-1**: chuyên gia duyệt từng node/edge → set `verified: true`; chốt nguồn cho **3 node + 2 edge `CẦN KIỂM CHỨNG`** (gồm bài thơ cụ thể của Hồ Xuân Hương). **Tooling đã sẵn:** `python src/review_queue.py` → sinh `build/review_queue.md` (phiếu duyệt accept/edit/reject). **Blocked-by-expert** — không phải việc code; Claude chỉ chuẩn bị phiếu, không tự duyệt.
- 🟡 `[code]` **T1.3 — M2 Content & Retrieval (RAG)**. *Đã làm:* `poc/src/rag.py` — hybrid **BM25 + semantic-stub** (token overlap) trên attrs+citation, có citation tracking, chạy offline. *Còn (MVP):* thay semantic-stub bằng **multilingual-e5-large + Qdrant** embeddings thật; layered content store đầy đủ.
  - *Acceptance (doc):* truy xuất đúng nội dung + citation — đạt offline trên slice; "hybrid vượt pure-semantic" cần embeddings thật để đo.
- ⬜ `[code]` **T1.4 — Vá nốt M1**: edge typing/filtering theo loại quan hệ + xác nhận query < 200ms trên 50 node (hiện đã đạt với 10 node).
  - *Acceptance (doc):* neighborhood + path-finding đúng trên 50 node, < 200ms.

### GĐ2 — M4 Scholar Agent (tương ứng "Tuần 2")

- ⬜ `[code]` RAG-powered Q&A trên corpus; **citation enforcement** (mọi khẳng định gắn nguồn); adaptive depth theo level user; cross-reference dị bản & truy nguyên điển.
- ⬜ `[design]` Quyết định LLM: Claude Sonnet + RAG chain. **Cần API key + theo dõi chi phí** (xem §6 cache: pre-compute nội dung node tĩnh 1 lần).
  - *Acceptance (doc):* trả lời chính xác có citation cho 20 câu hỏi test, không hallucinate (M9 verify).

### GĐ3 — M3 Discovery Map UI ("Tuần 3–4") — *ngôi sao của demo, đầu tư nhiều nhất*

- ⬜ `[frontend]` React + **D3.js force-directed** đọc `poc/build/graph.json`; physics simulation; cluster gravity theo theme.
- ⬜ `[frontend]` 3 trạng thái node (discovered / frontier nhấp nháy / hidden); **animation reveal edge mới** (khoảnh khắc aha); pan/zoom/tap.
- ⬜ `[frontend]` Lưu & load bản đồ cá nhân giữa session.
  - *Acceptance (doc):* render 50 node mượt, tap reveal hoạt động, animation edge mới rõ, bản đồ lưu được.
  - *Rủi ro (doc §8):* "Map UI làm nhẹ tay → demo không wow" — animation reveal phải đẹp.

### GĐ4 — M5 NPC + M9 Guard + M11 Analytics ("Tuần 5")

- 🟡 `[code]` **M5 Narrator/NPC**. *Đã làm:* `poc/src/narrator.py` — 3 persona nhất quán, dialogue grounded từ KG (Guard PASS = không bịa), curiosity hook qua aha edge (→ Hồ Xuân Hương), né khéo khi ngoài KG; StubLLM offline. *Còn (chờ key):* thoại tự nhiên bằng `claude-haiku-4-5`; nối M5 vào tap-node trong bản đồ M3.
  - *Acceptance (doc):* 3 NPC nhất quán + không sai fact + tạo hook — **đạt offline**; chất lượng thoại cần LLM.
  - *Rủi ro (doc §8):* bỏ M5 → thành "wiki có graph", không phải game → **bắt buộc POC** (nay đã có).
- 🟡 `[code]` **M9 Guard Agent**. *Đã làm:* `poc/src/guard.py` — lõi tất định offline đối chiếu node/edge với KG (bắt bịa/sai chiều/sai loại), citation, cờ verified; `check_grounding` cho output Scholar. *Còn (chờ key):* fact-check **văn xuôi** + anachronism bằng `claude-haiku-4-5`; tích hợp gọi Guard ngay trong luồng Scholar/NPC.
  - *Acceptance (doc):* bắt ≥ 90% lỗi fact — **đạt 100% (5/5)** cho lớp lỗi cấu trúc trên test set; lớp lỗi diễn giải cần LLM để đo.
- 🟡 `[frontend]` **M11 Analytics**. *Đã làm:* instrument trong `poc/web/index.html` (panel 📊) — track reveal/view/aha, **time-to-first-aha**, funnel 3 bước, lịch sử phiên + TTFA trung bình (localStorage). *Còn (MVP):* drop-off/retention thật, dashboard tách riêng, gửi event về backend.
  - *Acceptance (doc):* track full funnel + đo time-to-first-aha — **đạt offline ngay trên bản đồ**.

### GĐ5 — Polish + Demo ("Tuần 6")

- ⬜ `[code]` **Onboarding nhẹ (NPC-led)** đưa người dửng dưng vào đúng slice Tố Nga. *Lưu ý: đây KHÔNG phải M8 đầy đủ (M8 cá nhân hóa/profile là MVP) — chỉ một lối vào kịch bản sẵn để thỏa tiêu chí "người chưa biết gì" của §5.3.*
- ⬜ Ghép luồng Tố Nga end-to-end mượt; đo time-to-first-aha qua M11; chuẩn bị kịch bản demo.
- ⬜ Chạy thử với người thật chưa biết gì về văn hóa → xác nhận đạt 5 bước §5.3.

---

## 4. Cross-cutting (làm dần, không thuộc một GĐ)

- ⬜ `[code]` **Chiến lược cache/chi phí** (doc §6): pre-compute + verify sẵn nội dung Scholar cho mọi node khi nạp KG (chạy offline 1 lần); cache theo node; prompt caching. Mục tiêu latency < 2s/tương tác.
- ⬜ `[code]` **CI gate**: chạy `validate.py` tự động, fail nếu có lỗi schema/citation trước khi merge content.
- ⬜ `[code]` Test tối thiểu cho M1/M10 (query đúng, validator bắt lỗi cố ý).
- ⬜ `[design]` Cân nhắc `git init` cho repo (hiện chưa phải git repo) để version-control content + code.

---

## 5. Rủi ro & chặn (doc §8 + thực tế)

| Rủi ro | Mức | Giảm thiểu |
|---|---|---|
| **Throughput nội dung + chuyên gia** (nút thắt #1) | Cao | Có cộng tác viên chuyên môn từ đầu; seed "nhỏ mà dày" thay vì rộng |
| Claim chưa nguồn ("47 bài", aha edge HXH) | Cao | Đã gắn cờ `CẦN KIỂM CHỨNG`; expert chốt bài cụ thể, không bịa |
| Map UI không "wow" | Cao | Đầu tư M3 nhiều nhất; animation reveal đẹp |
| Chi phí/độ trễ LLM | Trung | Cache nội dung tĩnh; model nhỏ cho Narrator/Guard |
| Cần API key Claude (Sonnet/Haiku) | Trung | Chuẩn bị trước GĐ2 |

---

## 6. Sau POC — MVP (để không mất dấu, KHÔNG làm bây giờ)

- Module: **M6 Director · M7 Player State · M8 Onboarding cá nhân hóa · M12 User/Session** (Đặc tả §5.1).
- **Creation Layer** (visual novel studio, UGC) · **Living Archive** (digital twin nghệ nhân).
- **Mở rộng mảng văn hóa** (cổ phục/lễ hội/âm nhạc…) — chỉ thêm node/edge type + data, không xây lại (Đặc tả §4.4).
- **Data Science engine**: offline cultural insight + online player modeling (Report §3).

---

## 7. Bước kế tiếp ngay (đề xuất)

Hai hướng song song được:
1. **Mở rộng seed lên ~50 node** (T1.1) — đẩy density qua mốc, làm cụm đủ dày để fog-of-war "sáng vùng". *Việc nội dung, mình làm được phần khung; phần fact cần expert duyệt.*
2. **Dựng M2 (RAG) + M4 (Scholar)** (T1.3 + GĐ2) đọc `build/graph.json` để trả lời có citation — *việc code, mình tự chạy được, nhưng cần API key Claude cho phần agent.*

> Khuyến nghị: làm **(1) trước** để có đủ dữ liệu thật cho (2) test — đúng nguyên tắc "không có data thì không test được gì".
