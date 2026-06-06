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
│   └── kg.py            # (b) M1 KG engine: neighborhood, path-finding, subgraph, export
├── build/graph.json     #     Output cho Discovery Map UI (M3) tiêu thụ — sinh bởi kg.py
└── requirements.txt
```

## Chạy

```bash
pip install -r requirements.txt
python src/validate.py     # gate nội dung trước khi nạp (exit !=0 nếu có lỗi)
python src/kg.py           # nạp KG + chạy 3 use case M1 + xuất build/graph.json
```

## Trạng thái hiện tại (trung thực)

- ✅ Schema chốt (8 node type, 13 edge type, ràng buộc endpoint) — `SCHEMA.md`.
- ✅ Pipeline M10: authoring YAML → validate (schema + citation + quality gate) → load.
- ✅ M1 query chạy: neighborhood, path-finding, subgraph, export JSON.
- ✅ UC2 tìm đúng aha path: `Đầu lòng hai ả tố nga → Tố Nga → Hồ Xuân Hương`.
- ✅ Seed mở rộng tới **31 node / 47 edge**, density **3.03 ≥ 3.0 (đạt)** — đoạn mở đầu Kiều (câu 1–20) + 2 cụm theme (Mỹ nhân trong thơ Nôm ↔ Hồng nhan bạc mệnh, nối qua Thúy Kiều).
- ⚠️ **0/31 node, 0/47 edge đã `verified`** — chưa có chuyên gia văn hóa duyệt. Quality gate §3.3 đòi 100%.
- ⚠️ **2 aha edge đang `CẦN KIỂM CHỨNG`** (claim Hồ Xuân Hương dùng điển Tố Nga mỉa mai) + vài node nguồn Hán
  (滄海桑田, niên đại Thanh Tâm Tài Nhân) — đây chính là vấn đề "47 bài thơ Nôm": để chuyên gia chốt **nguồn cụ thể**, KHÔNG bịa citation.
- ⚠️ Cụm **Hồng nhan bạc mệnh** chưa có aha edge — cần một kết nối cross-author bất ngờ (Vòng 2).

## Việc tiếp theo

1. **Chuyên gia kiểm chứng**: duyệt 31 node + 47 edge → set `verified: true`; chốt nguồn cho 2 aha edge + node `CẦN KIỂM CHỨNG`.
2. **Mở rộng seed** tới ~50 node / ~120 edge (đã có 31) + thêm cross-author edges (Vòng 2) — chỉ thêm file YAML trong `content/`.
3. **M2 (RAG)** + **M4 (Scholar)** đọc `build/graph.json` + nội dung node để giải thích có citation.
4. **M3 (Discovery Map UI)** render `build/graph.json` với fog-of-war.
