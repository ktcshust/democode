"""Edge / Connection Discovery (lite) — đề xuất 'candidate aha edge' cho chuyên gia duyệt.

Thuộc LỚP KHAI THÁC dữ liệu (xem NEXT_PLAN.md). Quét KG tìm cặp node CHƯA nối nhưng
'đáng nối' theo tín hiệu CẤU TRÚC (Adamic-Adar + hàng xóm chung), ưu tiên cặp BẮC CẦU
giữa hai cụm chủ đề khác nhau và có edge type 'aha' hợp schema.

Nguyên tắc: **KHÔNG tự thêm edge** — chỉ đề xuất, expert accept/reject. Offline, KHÔNG cần key.

Hạn chế thật (small-data): trên 45 node tín hiệu mỏng, dễ ra cặp 'anh em cùng cha' (cùng symbolize
một khái niệm). Sức mạnh thật đến khi (1) KG lớn và (2) cắm lớp SEMANTIC (e5) — xem ghi chú cuối file.

Chạy: python discover.py  -> build/candidate_edges.md + in top đề xuất.
"""
from __future__ import annotations

import math
import os
import sys

import networkx as nx

from common import POC_DIR, force_utf8_stdout, load_schema
from embeddings import cosine, get_embedder, l2_normalize
from kg import build_graph
from rag import node_document

TOP_N = 12


def themes_of(g: nx.DiGraph) -> dict[str, str | None]:
    th: dict[str, str | None] = {}
    for s, t, d in g.edges(data=True):
        if d.get("type") == "BELONGS_TO" and g.nodes[t].get("type") == "Theme":
            th.setdefault(s, t)
    return th


def valid_candidates(schema: dict, ta: str, tb: str):
    """Các edge hợp schema cho cặp loại (ta,tb) — cả 2 chiều. Trả [(src_type_is_a, etype, aha)]."""
    out = []
    for et, spec in schema["edge_types"].items():
        eps = [tuple(p) for p in spec.get("endpoints", [])]
        if (ta, tb) in eps:
            out.append((True, et, bool(spec.get("aha"))))
        if (tb, ta) in eps:
            out.append((False, et, bool(spec.get("aha"))))
    return out


def main() -> int:
    force_utf8_stdout()
    g = build_graph()
    u = g.to_undirected(as_view=True)
    schema = load_schema()
    theme = themes_of(g)
    nodes = list(g.nodes())

    # Lớp semantic (e5) — bật nếu có embedder; None -> structural-only (không regress)
    emb = get_embedder()
    node_vec: dict[str, list[float]] = {}
    if emb:
        vs = emb.passages([node_document(g.nodes[i]) for i in nodes])
        node_vec = {i: l2_normalize(v) for i, v in zip(nodes, vs)}

    proposals = []
    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):
            a, b = nodes[i], nodes[j]
            if g.has_edge(a, b) or g.has_edge(b, a):
                continue  # đã nối rồi
            ta, tb = g.nodes[a]["type"], g.nodes[b]["type"]
            cands = valid_candidates(schema, ta, tb)
            if not cands:
                continue  # không edge type nào hợp schema cho cặp loại này
            common = set(u.neighbors(a)) & set(u.neighbors(b))
            sem = cosine(node_vec[a], node_vec[b]) if emb else 0.0
            if not common and not (emb and sem >= 0.80):
                continue  # không hàng xóm chung & không gần nghĩa -> bỏ
            aa = sum(1.0 / math.log(u.degree(w)) for w in common if u.degree(w) > 1)

            # chọn edge type đề xuất: ưu tiên aha
            cands.sort(key=lambda c: (not c[2]))  # aha=True lên trước
            a_is_src, etype, is_aha = cands[0]
            src, tgt = (a, b) if a_is_src else (b, a)

            cross = theme.get(a) != theme.get(b)  # bắc cầu xuyên cụm?
            base = aa + (3.0 * sem if emb else 0.0)
            score = base * (2.0 if is_aha else 1.0) * (1.5 if cross else 1.0)
            proposals.append({
                "src": src, "tgt": tgt, "etype": etype, "aha": is_aha, "cross": cross,
                "score": score, "cn": len(common), "sem": round(sem, 3),
                "common": [g.nodes[w]["label"] for w in list(common)[:3]],
            })

    proposals.sort(key=lambda p: p["score"], reverse=True)
    top = proposals[:TOP_N]

    lines = [
        "# Candidate aha edges — đề xuất tự động (Edge Discovery lite)",
        "",
        "> ⚙️ Sinh bởi `src/discover.py` (cấu trúc, offline). **Chỉ đề xuất** — chuyên gia accept/reject;",
        "> accept thì thêm edge vào `content/*.yaml` (kèm citation), rồi chạy lại `validate.py`.",
        "> ⚠️ Small-data: tín hiệu còn mỏng trên 45 node; mạnh dần khi KG lớn + cắm semantic (e5).",
        "",
        f"Tổng cặp xét: {len(proposals)} · hiển thị top {len(top)}.",
        "",
        "| # | Đề xuất | aha? | xuyên cụm? | điểm | sem | hàng xóm chung | Duyệt | Ghi chú |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for k, p in enumerate(top, 1):
        edge = f"`{g.nodes[p['src']]['label']}` –{p['etype']}→ `{g.nodes[p['tgt']]['label']}`"
        lines.append(f"| {k} | {edge} | {'✨' if p['aha'] else ''} | {'✔' if p['cross'] else ''} | "
                     f"{p['score']:.2f} | {p['sem']:.2f} | {', '.join(p['common'])} ({p['cn']}) |  |  |")

    out = os.path.join(POC_DIR, "build", "candidate_edges.md")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"== Edge Discovery (lite) · xét {len(proposals)} cặp · top {len(top)} ==")
    for k, p in enumerate(top[:6], 1):
        tag = ("✨aha " if p["aha"] else "") + ("⤫xuyên-cụm" if p["cross"] else "")
        print(f"  {k}. {g.nodes[p['src']]['label']} -{p['etype']}-> {g.nodes[p['tgt']]['label']}"
              f"  (điểm {p['score']:.2f}; chung: {', '.join(p['common'])}) {tag}")
    print(f"\n✓ Phiếu đề xuất -> {os.path.relpath(out, POC_DIR)} (cho chuyên gia accept/reject)")

    # --- Cắm SEMANTIC sau (no-key, nhưng cần model): với mỗi cặp, thêm cosine(e5(doc_a), e5(doc_b))
    #     vào score -> bắt được 'gần nghĩa nhưng chưa nối' mà cấu trúc bỏ sót. Để Phase 2 cùng RAG thật.
    return 0


if __name__ == "__main__":
    sys.exit(main())
