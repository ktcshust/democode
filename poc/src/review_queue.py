"""M10 §3.5 (Review) — sinh 'phiếu duyệt chuyên gia' cho T1.2.

Đọc content/*.yaml -> xuất build/review_queue.md: bảng từng node/edge kèm citation đề xuất
và cột accept/edit/reject để chuyên gia văn hóa duyệt. Ưu tiên đẩy các mục 'CẦN KIỂM CHỨNG'
và chưa verified lên đầu.

Vòng lặp T1.2: chuyên gia duyệt trên phiếu -> cập nhật `verified: true` + sửa `citation`
trong YAML nguồn -> chạy lại validate.py (số verified tăng dần tới 100%).

Chạy: python review_queue.py
"""
from __future__ import annotations

import os
import sys

from common import POC_DIR, force_utf8_stdout, load_content

FLAG = "CẦN KIỂM CHỨNG"
LABEL_FIELDS = ("title", "name", "text", "han_text", "definition")


def summary(node: dict) -> str:
    a = node.get("attrs", {}) or {}
    for f in LABEL_FIELDS:
        if a.get(f):
            return str(a[f])[:50]
    return node.get("id", "?")


def needs_check(item: dict) -> bool:
    return FLAG in (item.get("citation") or "") or item.get("verified") is not True


def md_escape(s: str) -> str:
    return (s or "").replace("|", "\\|").replace("\n", " ")


def main() -> int:
    force_utf8_stdout()
    content = load_content()
    nodes, edges = content["nodes"], content["edges"]

    flagged_nodes = [n for n in nodes if FLAG in (n.get("citation") or "")]
    flagged_edges = [e for e in edges if FLAG in (e.get("citation") or "")]
    n_unver = sum(1 for n in nodes if n.get("verified") is not True)
    e_unver = sum(1 for e in edges if e.get("verified") is not True)

    lines: list[str] = []
    add = lines.append

    add("# Phiếu duyệt chuyên gia — T1.2 (Review, M10 workflow §3.5)")
    add("")
    add("> ⚙️ **File này sinh tự động** bởi `src/review_queue.py` từ `content/*.yaml` — ĐỪNG sửa tay.")
    add("> Chuyên gia duyệt trên đây → cập nhật `verified: true` + sửa `citation` trong **YAML nguồn**")
    add("> → chạy lại `validate.py` (số verified tăng). T1.2 xong khi **0 mục CẦN KIỂM CHỨNG & 100% verified**.")
    add(">")
    add("> Ký hiệu cột *Duyệt*: ✅ chấp nhận · ✏️ sửa (ghi nguồn đúng ở *Ghi chú*) · ❌ loại")
    add("")
    add(f"**Tổng:** {len(nodes)} node, {len(edges)} edge · "
        f"chưa verified: {n_unver} node / {e_unver} edge · "
        f"**CẦN KIỂM CHỨNG: {len(flagged_nodes)} node / {len(flagged_edges)} edge**")
    add("")

    add("## ⚠️ Ưu tiên 1 — các mục CẦN KIỂM CHỨNG")
    add("")
    if not (flagged_nodes or flagged_edges):
        add("_(không có)_")
    else:
        add("| Đối tượng | Nội dung | Citation hiện tại | Duyệt | Nguồn đúng / Ghi chú | Người duyệt |")
        add("|---|---|---|---|---|---|")
        for n in flagged_nodes:
            add(f"| `{n['id']}` ({n['type']}) | {md_escape(summary(n))} | {md_escape(n.get('citation'))} |  |  |  |")
        for e in flagged_edges:
            label = f"{e.get('source')} -{e.get('type')}-> {e.get('target')}"
            add(f"| `{md_escape(label)}` | (edge) | {md_escape(e.get('citation'))} |  |  |  |")
    add("")

    add("## Node — toàn bộ")
    add("")
    add("| ID | Type | Nội dung | Citation | Duyệt | Ghi chú | Người duyệt |")
    add("|---|---|---|---|---|---|---|")
    for n in nodes:
        mark = "🔴" if needs_check(n) else "🟢"
        add(f"| {mark} `{n['id']}` | {n['type']} | {md_escape(summary(n))} | {md_escape(n.get('citation'))} |  |  |  |")
    add("")

    add("## Edge — toàn bộ")
    add("")
    add("| Edge | Citation | Duyệt | Ghi chú | Người duyệt |")
    add("|---|---|---|---|---|")
    for e in edges:
        mark = "🔴" if needs_check(e) else "🟢"
        label = f"{e.get('source')} -{e.get('type')}-> {e.get('target')}"
        add(f"| {mark} `{md_escape(label)}` | {md_escape(e.get('citation'))} |  |  |  |")
    add("")

    out = os.path.join(POC_DIR, "build", "review_queue.md")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"✓ Sinh phiếu duyệt -> {os.path.relpath(out, POC_DIR)}")
    print(f"  {len(nodes)} node, {len(edges)} edge · "
          f"CẦN KIỂM CHỨNG: {len(flagged_nodes)} node / {len(flagged_edges)} edge · "
          f"chưa verified: {n_unver} node / {e_unver} edge")
    return 0


if __name__ == "__main__":
    sys.exit(main())
