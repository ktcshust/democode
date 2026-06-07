# Phần còn lại CẦN yếu tố bên ngoài

> Mọi thứ trong POC đã **chạy offline**. Chỉ còn **2 thứ chặn** việc biến nó thành "thật" + được phép demo.
> File này gom đúng 2 chặn đó để khỏi lạc.

---

## 1. 🔑 `ANTHROPIC_API_KEY` — chặn KỸ THUẬT

**Hiện trạng:** M4 (Scholar), M5 (NPC), M9 (Guard – phần văn xuôi) đang chạy **StubLLM offline**
(ghép câu từ nội dung KG, *không sinh*). Đúng/không-bịa, nhưng thoại khô.

**Cách mở khóa:** đặt biến môi trường rồi chạy lại — **đổi 0 dòng code** (`get_llm()` tự phát hiện key):
```
# Windows PowerShell
$env:ANTHROPIC_API_KEY = "sk-ant-..."
python poc/src/scholar.py        # giờ trả lời bằng Claude thật
python poc/src/server.py         # map tap -> thoại NPC/Scholar thật
```

**Khi có key, làm được:**
| Việc | Module | Model |
|---|---|---|
| Trả lời sinh thật + đo acceptance "20 câu không hallucinate" | M4 Scholar | `claude-sonnet-4-6` |
| Thoại NPC tự nhiên theo persona | M5 Narrator | `claude-haiku-4-5` |
| Fact-check **văn xuôi** + anachronism (ngoài phần cấu trúc đã có) | M9 Guard | `claude-haiku-4-5` |
| Pre-compute + cache nội dung node (chiến lược chi phí §6) | M2/M4 | sonnet (1 lần offline) |

**Chi phí:** nhỏ ở quy mô POC — phần lớn nội dung TĨNH nên sinh + cache **một lần** (vài trăm call),
tương tác người chơi chỉ 1–2 call model rẻ. Xem Đặc tả §6.

---

## 2. 🧑‍🏫 Chuyên gia văn hóa — chặn NỘI DUNG (= GATE T1.2)

**Hiện trạng:** 45 node / 79 edge, **0 đã `verified`**; **5 node + 2 edge** gắn cờ `CẦN KIỂM CHỨNG`:
- aha edge trung tâm: `to_nga --ALSO_USED_BY--> ho_xuan_huong` và `ho_xuan_huong --CONTRASTS_WITH--> ve_dep_ly_tuong` (claim "Hồ Xuân Hương dùng điển Tố Nga mỉa mai" — chưa chốt bài thơ cụ thể).
- nguồn Hán cần xác minh xuất xứ: `滄海桑田` (bể dâu), `傾國傾城` (nghiêng nước nghiêng thành), niên đại Thanh Tâm Tài Nhân.

**Cách mở khóa (quy trình M10 §3.5):**
```
python poc/src/review_queue.py        # sinh build/review_queue.md (phiếu duyệt)
# chuyên gia đánh ✅/✏️/❌ trên phiếu
# -> sửa citation + đặt verified: true trong poc/content/*.yaml
python poc/src/validate.py            # số verified tăng dần tới 100%
```

**Khi xong, làm được:**
- **Đóng GATE-1** → được phép demo / tuyên "POC thành công" (Đặc tả §5.3, rủi ro §8).
- Chốt **aha edge Hồ Xuân Hương** → cụm "Hồng nhan bạc mệnh" có aha edge.
- Bổ sung **Vòng 2 cross-author edges** → edge density tiến tới mốc ~120.

---

## 3. 👤 Người dùng thật — để ĐO "POC thành công" (sau (1)+(2))

M11 Analytics đã sẵn (panel 📊 trong bản đồ). Sau khi bật agent thật + đóng GATE:
cho **một người chưa biết gì về văn hóa** ngồi xuống → đo **time-to-first-aha** và 5 bước §5.3.
Đó là phép thử cuối định nghĩa POC thành công.

---

## 4. ⚙️ RAG-thật / semantic (KHÔNG phải chặn — chỉ là cài đặt nặng)

Pipeline e5 đã dựng sẵn (`embeddings.py`); M2 + `discover.py` tự bật semantic khi:
```
pip install -r poc/requirements-rag.txt    # tải multilingual-e5-large ~GB, KHÔNG cần key
```
Không cài thì tự lùi về token-overlap (không lỗi). Khác với (1)/(2): đây không chặn gì, chỉ là
download nặng — làm khi nào tiện.

### Tóm tắt
| Chặn | Loại | Mở khóa bằng | Không có thì |
|---|---|---|---|
| API key | kỹ thuật | đặt env var | agent chạy Stub offline (đã hoạt động) |
| Chuyên gia | nội dung | review_queue → verified | không được demo (GATE-1) |
| Người dùng test | đo lường | chạy thử + 📊 | chưa chứng minh được "magic" |
