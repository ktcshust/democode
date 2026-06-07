# POC — Hành Trình Kho Báu (slice Tố Nga)

Hiện thực bước đầu của **M10 (Content Ingestion)** + **M1 (Knowledge Graph Engine)** cho
vertical slice "luồng Tố Nga". Mục tiêu của bước này: chốt schema chuẩn và chứng minh ở tầng
engine rằng một câu Kiều có thể dẫn tới một "aha edge" bất ngờ (→ Hồ Xuân Hương) — đúng phần
lõi mà Đặc tả §2.4 / Hình 3 mô tả.

## Cấu trúc

```
poc/
├── SCHEMA.md            # (a) Bản reconcile: chốt node/edge chuẩn, giải mâu thuẫn 3 tài liệu
├── schema/schema.yaml   #     Bản máy đọc của schema (validator + loader dùng)
├── content/to_nga.yaml  # (b) M10 authoring format — seed slice Tố Nga
├── src/
│   ├── common.py        #     Loader schema + content
│   ├── validate.py      # (b) M10 validate: schema, endpoint, citation, quality gate
│   ├── kg.py            # (b) M1 KG engine: neighborhood, path-finding, subgraph, export
│   ├── rag.py           # (b) M2 Content & Retrieval — BM25 + semantic (e5 nếu cài, else token-overlap)
│   ├── embeddings.py    #     RAG-thật: embedder e5 pluggable + vector index cosine (dùng chung discover)
│   ├── scholar.py       # (b) M4 Scholar Agent — RAG Q&A; StubLLM offline / claude-sonnet-4-6
│   ├── narrator.py      # (b) M5 Narrator/NPC — persona đối thoại grounded; StubLLM / claude-haiku-4-5
│   ├── guard.py         # (b) M9 Guard — fact-check cấu trúc vs KG (offline) / claude-haiku-4-5
│   ├── server.py        #     Bridge: serve web/ + /api/{scholar,npc,guard} cho map gọi live
│   ├── discover.py      #     Edge-Discovery-lite: đề xuất candidate aha edge (structural, offline)
│   └── review_queue.py  #     M10 §3.5 Review: sinh phiếu duyệt chuyên gia (T1.2)
├── tests/test_poc.py    #     Test/CI (9 test) — python poc/tests/test_poc.py
├── build/graph.json     #     Output cho Discovery Map UI (M3) tiêu thụ — sinh bởi kg.py
├── build/review_queue.md#     Phiếu duyệt chuyên gia — sinh bởi review_queue.py (T1.2/GATE-1)
└── requirements.txt
```

## Chạy

```bash
pip install -r requirements.txt
# (tùy chọn) bật RAG-thật semantic (e5): pip install -r requirements-rag.txt   # tải model ~GB, no key
python src/validate.py     # gate nội dung trước khi nạp (exit !=0 nếu có lỗi)
python src/kg.py           # nạp KG + chạy 3 use case M1 + xuất build/graph.json
python src/rag.py          # M2: demo truy vấn RAG (offline, không cần API key)
python src/scholar.py      # M4: Scholar Q&A (StubLLM offline; tự dùng Claude nếu có ANTHROPIC_API_KEY)
python src/narrator.py     # M5: NPC giới thiệu node qua persona (offline) + Guard grounding
python src/guard.py        # M9: fact-check vs KG + đo catch-rate (offline)
python src/discover.py     # đề xuất candidate aha edge -> build/candidate_edges.md (cho expert duyệt)
python src/review_queue.py # sinh phiếu duyệt chuyên gia (T1.2) -> build/review_queue.md
python tests/test_poc.py   # chạy test/CI (9 test, offline)
python src/server.py       # bridge: mở http://localhost:8000 -> map gọi M4/M5/M9 LIVE khi tap node
```

## Trạng thái hiện tại (trung thực)

- ✅ Schema chốt (8 node type, 13 edge type, ràng buộc endpoint) — `SCHEMA.md`.
- ✅ Pipeline M10: authoring YAML → validate (schema + citation + quality gate) → load.
- ✅ M1 query chạy: neighborhood, path-finding, subgraph, export JSON.
- ✅ UC2 tìm đúng aha path: `Đầu lòng hai ả tố nga → Tố Nga → Hồ Xuân Hương`.
- ✅ Seed mở rộng tới **45 node / 79 edge**, density **3.51 ≥ 3.0 (đạt)** — đoạn mở đầu + chân dung chị em Kiều (câu 1–30) + 2 cụm theme (Mỹ nhân trong thơ Nôm ↔ Hồng nhan bạc mệnh, nối qua Thúy Kiều).
- ✅ **M2 (RAG) + M4 (Scholar) chạy OFFLINE** (StubLLM, không cần API key): RAG truy xuất đúng node + citation; Scholar từ chối khi câu hỏi ngoài KG (**không bịa**). Cắm `claude-sonnet-4-6` tự động khi có `ANTHROPIC_API_KEY`.
- ✅ **M3 Discovery Map UI** (`web/index.html`): D3 fog-of-war, aha-edge lóe sáng + toast, pan/zoom/tap, lưu/load tiến trình (localStorage). **Mở:** chạy `python src/kg.py` rồi double-click `poc/web/index.html` (offline — D3 đã vendored). Tap node nhấp nháy ở viền để khám phá.
- ✅ **M5 Narrator/NPC** (`src/narrator.py`): 3 persona đối thoại **grounded từ KG** (Guard xác nhận không bịa), curiosity hook qua aha edge (Tố Nga → Hồ Xuân Hương), né khéo khi ngoài KG. → **Tier-1 Core Spine (M1–M5) đủ.**
- ✅ **Edge-Discovery-lite** (`src/discover.py`): tự đề xuất **candidate aha edge** (lớp khai thác dữ liệu) → `build/candidate_edges.md`; **chỉ đề xuất, expert duyệt** (đã bắt được 1 đề xuất nhìn hợp lý nhưng sai → đúng lý do cần human).
- ✅ **RAG-thật (e5-ready)** (`src/embeddings.py`): M2 + discover dùng `multilingual-e5-large` (vector index cosine) khi cài `requirements-rag.txt`, else token-overlap (**không regress**). Pipeline đã verify; chỉ cần `pip install` + tải model ~GB để bật semantic thật. **Không cần key.**
- ✅ **M9 Guard** (`src/guard.py`): fact-check cấu trúc offline — bắt **5/5 lỗi cố tình** (node/edge bịa, sai chiều, sai loại) = 100%, không báo nhầm claim đúng; cảnh báo "chưa kiểm chứng". Phần fact-check văn xuôi/anachronism cắm `claude-haiku-4-5` khi có key.
- ✅ **M11 Analytics**: instrument trong bản đồ (nút **📊 Thống kê**) — đo **time-to-first-aha**, funnel 3 bước, lịch sử phiên + TTFA trung bình (localStorage). Không cần key.
- ⏳ **Chờ `ANTHROPIC_API_KEY`**: M4 (sinh thật) + M9 (fact-check văn xuôi) + M5 (NPC) cần key. M1/M2/M3/M11 + lõi M9 không cần key.
- ⚠️ **0/45 node, 0/79 edge đã `verified`** — chưa có chuyên gia văn hóa duyệt. Quality gate §3.3 đòi 100%.
- ⚠️ **2 aha edge đang `CẦN KIỂM CHỨNG`** (claim Hồ Xuân Hương dùng điển Tố Nga mỉa mai) + vài node nguồn Hán
  (滄海桑田, niên đại Thanh Tâm Tài Nhân) — đây chính là vấn đề "47 bài thơ Nôm": để chuyên gia chốt **nguồn cụ thể**, KHÔNG bịa citation.
- ⚠️ Cụm **Hồng nhan bạc mệnh** chưa có aha edge — cần một kết nối cross-author bất ngờ (Vòng 2).

## Việc tiếp theo

1. **Chuyên gia kiểm chứng**: duyệt 31 node + 47 edge → set `verified: true`; chốt nguồn cho 2 aha edge + node `CẦN KIỂM CHỨNG`.
2. **Mở rộng seed** tới ~50 node / ~120 edge (đã có 31) + thêm cross-author edges (Vòng 2) — chỉ thêm file YAML trong `content/`.
3. **M2 (RAG)** + **M4 (Scholar)** đọc `build/graph.json` + nội dung node để giải thích có citation.
4. **M3 (Discovery Map UI)** render `build/graph.json` với fog-of-war.
