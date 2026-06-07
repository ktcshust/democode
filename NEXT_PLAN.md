# Kế hoạch tiếp theo (sau khi POC này xong)

> Đây là **đề xuất của mình** dựa trên: (1) báo cáo tổng hiện trạng POC, (2) điều dự án "mong cầu"
> — khoảnh khắc *aha*, bản đồ *khoe được*, cú hook *"văn hóa này là của mình"*, và tính *tổng quát* (không khóa vào Kiều).
> Tài liệu gốc: [plan.md](plan.md) (POC), [poc/EXTERNAL.md](poc/EXTERNAL.md) (chặn ngoài), md/ (3 tài liệu nguồn).

## Nguyên tắc xuyên suốt
**Validate rẻ trước khi mở rộng.** POC mới *dựng xong khung* (M1–M5 + M9 + M11, offline). Chưa có
bằng chứng "magic" chạm người thật. Vì vậy việc đầu tiên KHÔNG phải xây thêm, mà là **chứng minh
cái đang có lay động được người dùng** — rồi mới đổ công mở rộng theo đúng chỗ wow nhất.

---

## Phase 0 — ĐÓNG POC (1–2 tuần, không xây mới)
Mục tiêu: lấy tín hiệu go/no-go thật.
1. **Bật agent thật**: có `ANTHROPIC_API_KEY` → M4/M5/M9 chuyển từ Stub sang Claude (đổi 0 dòng).
2. **Đóng GATE T1.2**: chuyên gia duyệt 45 node/79 edge qua `review_queue.md`; chốt aha edge Hồ Xuân Hương.
3. **User test 10 phút**: vài người *chưa biết gì về văn hóa* → đo **time-to-first-aha** (M11 có sẵn) + nghe họ có thốt "ồ, hóa ra thế" không.
4. **Quyết định**: đạt §5.3 → đi tiếp; không đạt → sửa đúng chỗ rớt (đừng mở rộng).

→ *Chi tiết hai chặn ở [poc/EXTERNAL.md](poc/EXTERNAL.md).*

## Phase 1 — Khuếch đại WOW rẻ nhất (tận dụng cái đã có)
Đặt cược vào thứ "khoe được" — đúng chất Gen Z mình đã phân tích.
- **Bản đồ cá nhân chia sẻ được**: export ảnh/link bản đồ "của tôi" (đã có M3 + lưu localStorage) → virality cao, effort thấp.
- **Đánh bóng khoảnh khắc aha**: animation/âm thanh khi edge lóe; thêm 2–3 aha edge nữa trong slice (cần expert).
- **Onboarding theo profile (M8 nhẹ)**: 2–3 lối vào (học sinh / tò mò MV / cho bé) thay vì một entry cứng.

## Phase 2 — Chứng minh TỔNG QUÁT + retrieval thật
Trả lời "engine có khóa vào Kiều không?" (Đặc tả §4.4) và tiến tới cú hook "của mình".
- **Embeddings thật**: thay semantic-stub bằng `multilingual-e5-large` + **Qdrant** → retrieval chất lượng (đo "hybrid > pure-semantic").
- **Mảng văn hóa thứ 2** (đề xuất: **cổ phục** hoặc **âm nhạc/xẩm**): seed 1 cụm dày → chứng minh thêm mảng = thêm data, không xây lại.
- **Real-world hook (sơ khai)**: dán đoạn text/tên bài → tìm kết nối về cội nguồn. Đây là mầm của cú "TikTok → nghệ nhân".

## Phase 3 — Vòng CÁ NHÂN HÓA (Tier-2 MVP)
Biến "một slice" thành "trải nghiệm vài giờ, không ai giống ai".
- **M12 User/Session** → **M7 Player State** → **M6 Director** → **M8 đầy đủ**: mỗi người một interest profile, một hướng khám phá.
- **Graph DB** (Neo4j/Memgraph) **khi có nhiều user đồng thời** — chuyển vì *concurrency/persistence*, không vì số node (Đặc tả §6.5).
- **M11 → backend**: đẩy event về server cho funnel/retention thật (hiện đang localStorage).

## Phase 4 — Sáng tạo + Cộng đồng + Di sản (đỉnh trải nghiệm)
- **Creation Layer**: visual novel studio — "Creation over consumption", grounded trong KB.
- **Living Archive**: digital twin nghệ nhân — cú wow cảm xúc nhất + tính cấp thiết "now or never" (Report §7). *Lưu ý đạo đức: nghệ nhân sở hữu dữ liệu, twin gắn nhãn AI.*
- **Community gallery + UGC loop**: chia sẻ tác phẩm → người khác khám phá tiếp.

---

## Lớp KHAI THÁC dữ liệu (ngoài 12 module *trải nghiệm*)

12 module là bộ máy **kể** văn hóa (nạp → lưu → truy xuất → giải thích → kể → cá nhân hóa → đo).
Để **vắt kiệt** dữ liệu (mọi trường, mọi loại) cần thêm lớp **khai thác** — hiện không module nào trong 12 sở hữu rõ:

| Module khai thác | Làm sớm được? | Phase | Ghi chú |
|---|---|---|---|
| **Edge/Connection Discovery** | ✅ POC (offline, no key) | Phase 0–1 | link-prediction (networkx) + (tùy chọn) e5 → **đề xuất aha edge** cho expert duyệt; gỡ nút thắt T1.2 |
| Insight/Mining (graph-analytics → DS offline) | 🟡 lite sớm | Phase 2 | centrality/community/bridge lite chạy được; stylometry/lineage/extinction cần *breadth* |
| Multimodal (ảnh/âm thanh/video) | ❌ | Phase 2 (MVP) | cần dữ liệu + model; ~80% di sản không phải text |
| Feedback → curation | 🟡 | Phase 3 | dùng aha-event (M11) cải thiện KG; cần user thật |
| Provenance / dị bản / tranh luận nguồn | ✅ rẻ (schema) | bất kỳ | `citation` → field có nguồn + độ tin; giàu nhưng đang bị làm phẳng |

> Chỉ **Edge Discovery** vừa rẻ – offline – khuếch đại magic – gỡ nút thắt, nên **kéo vào POC được**; còn lại để MVP/sau.
> Đây chính là lớp biến "bộ máy *kể*" thành "bản đồ *sống* / tài sản" (hợp với hướng hậu-MVP ở trên).

## Xuyên suốt (làm dần từ Phase 0)
- **Cache/chi phí**: pre-compute nội dung node tĩnh (Đặc tả §6) ngay khi bật agent thật.
- **CI**: `poc/tests/test_poc.py` đã có → gắn vào pipeline; thêm test khi mở rộng.
- **Đội ngũ**: nút thắt #1 vẫn là **throughput nội dung + chuyên gia** (Report §6.3, rủi ro §8) — cần cộng tác viên chuyên môn đều tay, không phải thêm code.

## Một dòng
> Đừng vội xây MVP. **Đóng POC bằng dữ liệu thật trước** (Phase 0), rồi đổ công vào đúng chỗ wow:
> **bản đồ khoe được** → **mảng thứ 2 + retrieval thật** → **cá nhân hóa** → **sáng tạo & Living Archive**.
