# Schema chuẩn cho POC — bản reconcile (a)

> Mục đích: chốt **một** bộ node type + edge vocabulary duy nhất cho POC, giải các điểm
> lệch giữa 3 tài liệu (Đặc tả, Report, Slides) trước khi seed dữ liệu. Bản máy đọc được
> nằm ở [`schema/schema.yaml`](schema/schema.yaml) — validator và loader đều đọc từ đó.
> Phạm vi: **chỉ POC (luồng Tố Nga / Truyện Kiều)**. Các mảng MVP (cổ phục, lễ hội, âm nhạc)
> được liệt kê ở mục "Dự phòng MVP" để không mất dấu, nhưng KHÔNG nằm trong tập validate POC.

## Nguồn ưu tiên khi có mâu thuẫn

Khi 3 tài liệu nói khác nhau, **Đặc tả (`Dac_Ta_KG_va_9_Module`) thắng** cho POC — vì nó là
tài liệu triển khai POC. Report là tầm nhìn MVP; Hình vẽ là minh họa (có vài chỗ vẽ chưa khớp text).

## 1. Node types (8 — chốt theo Đặc tả §2.1)

| Node type | Tiếng Việt | Required attrs | Optional attrs |
|---|---|---|---|
| `Work` | Tác phẩm | `title` | `author`, `period`, `genre`, `original_language` |
| `Verse` | Câu thơ | `text`, `line_number` | `position_in_work`, `notes` |
| `Allusion` | Điển tích | `name`, `original_meaning` | `vn_derived_meaning`, `popularity` |
| `Source` | Nguồn Hán | `han_text`, `translation` | `origin` |
| `Concept` | Khái niệm | `definition` | `category` (aesthetic/moral/belief) |
| `Author` | Tác giả | `name` | `period`, `style`, `notable_works` |
| `Character` | Nhân vật | `name` | `role`, `description`, `appears_in` |
| `Theme` | Cụm chủ đề / Motif | `name` | `description` |

Mọi node thêm 2 field hạ tầng (mục 4): `citation`, `verified`.

## 2. Edge vocabulary (chốt cho POC)

3 nhóm ngữ nghĩa theo Đặc tả §2.2, kèm **ràng buộc endpoint** (đây là phần validator dùng để
bắt edge vô nghĩa):

| Edge type | Nhóm | Source → Target hợp lệ | Ghi chú |
|---|---|---|---|
| `DERIVED_FROM` | Nguồn gốc | Allusion → Source | Điển bắt nguồn từ nguồn Hán |
| `VARIANT_OF` | Nguồn gốc | Verse → Verse, Work → Work | Dị bản |
| `INSPIRED_BY` | Nguồn gốc | Work → Work/Source, Author → Author | Lấy cảm hứng (xuyên thời gian) |
| `EVOLVED_INTO` | Nguồn gốc | Source → Allusion, Allusion → Allusion | Tiến hóa thành |
| `CONTAINS` | Ngữ cảnh | Work → Verse | Tác phẩm chứa câu thơ |
| `USES_ALLUSION` | Ngữ cảnh | Verse → Allusion | Câu thơ dùng điển |
| `WRITTEN_BY` | Ngữ cảnh | Work → Author | Tác phẩm của tác giả |
| `DESCRIBES` | Ngữ cảnh | Verse → Character | Câu mô tả nhân vật |
| `SYMBOLIZES` | Ý nghĩa | Allusion → Concept, Source → Concept | Tượng trưng cho khái niệm |
| `ALSO_USED_BY` | Ý nghĩa | Allusion → Author | **edge "aha"** — xem quy tắc dưới |
| `CONTRASTS_WITH` | Ý nghĩa | Author → Concept, Author → Author | Cách dùng đối lập |
| `BELONGS_TO` | Ý nghĩa | Allusion/Verse/Concept/Character/Source → Theme | Thuộc cụm chủ đề |
| `MODERNIZED_AS` | Ý nghĩa | Allusion → Work/Concept | Hiện đại hóa thành (dự phòng) |

### Quy tắc "aha edge"
`ALSO_USED_BY` chỉ tạo được khoảnh khắc khám phá khi **tác giả đích KHÁC** tác giả đã
`WRITTEN_BY` tác phẩm chứa câu dùng điển. Validator cảnh báo (warning) nếu một cụm Theme
không có ít nhất 1 aha edge (`ALSO_USED_BY` hoặc `CONTRASTS_WITH`) — đúng quality gate §3.3.

## 3. Các điểm lệch đã giải

| # | Lệch giữa các tài liệu | Quyết định |
|---|---|---|
| 1 | Report dùng `ALLUDES_TO`; Đặc tả dùng `USES_ALLUSION` | Chốt **`USES_ALLUSION`**. `ALLUDES_TO` là alias bỏ. |
| 2 | Hình 3 ghi `CONTRASTS`; Đặc tả ghi `CONTRASTS_WITH` | Chốt **`CONTRASTS_WITH`**. |
| 3 | Hình 2 thêm `GROUPS_INTO` (Concept→Theme) không có trong text | Gộp vào **`BELONGS_TO`** (đã cho phép Concept→Theme). Bỏ `GROUPS_INTO`. |
| 4 | Hình 2 vẽ `ALSO_USED_BY` trỏ vào Nguyễn Du (tác giả gốc) | Sai về ngữ nghĩa. Chốt: `ALSO_USED_BY` phải trỏ **tác giả khác** (xem quy tắc aha). |
| 5 | Report có **5 agent** (thêm Tutor); Đặc tả **không có module Tutor** | POC **không** có Tutor riêng. Chức năng adaptive-depth/Socratic gộp vào **M4 (Scholar)** + **M6 (Director)**. Tutor là tầm nhìn MVP. |
| 6 | Report dùng `WORN_DURING`, `PERFORMED_AT`, `USED_IN`, `WORSHIPPED_AT` | Đó là edge **cross-domain MVP** (cổ phục/lễ hội/âm nhạc). Đưa vào "Dự phòng MVP", KHÔNG validate ở POC. |
| 7 | "8 node types" trong Đặc tả vs "8 entity" trong Report là **hai bộ khác nhau** | POC dùng bộ Đặc tả (Work/Verse/Allusion/Source/Concept/Author/Character/Theme). Bộ Report (Trang phục/Lễ hội/Âm nhạc...) là MVP. |

## 4. Hạ tầng chất lượng (quality gate §3.3)

Mỗi node & edge mang 2 field:
- `citation` — nguồn. **Không node/edge nào vào POC mà thiếu citation.**
- `verified` (bool) — đã được chuyên gia văn hóa duyệt chưa. Mục tiêu POC = 100% `true`.

Validator báo cáo: số node/edge thiếu citation (lỗi), số chưa `verified` (cảnh báo, để theo dõi
tiến độ kiểm chứng). Đây cũng là chỗ xử lý minh bạch vấn đề "47 bài thơ Nôm" — claim nào chưa có
nguồn thì để `verified: false` + ghi rõ, **không bịa citation**.

## 5. Dự phòng MVP (KHÔNG validate ở POC)

- Node types thêm: `Costume`, `Festival`, `Music`, `Location`, `TimePeriod`.
- Edge types thêm: `WORN_DURING`, `PERFORMED_AT`, `USED_IN`, `WORSHIPPED_AT`.
- Agent Tutor (Socratic, IRT-based) — tầng MVP.

Thêm mảng = thêm node/edge type vào `schema.yaml` + thêm data; không phải xây lại hệ thống
(đúng luận điểm Đặc tả §4.4).
