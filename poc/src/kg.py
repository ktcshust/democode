"""M1 — Knowledge Graph Engine (POC: networkx + JSON).

Cấp các truy vấn lõi mà M3/M4 sẽ gọi:
  - neighborhood(node)         : node lân cận trực tiếp (+ loại edge)
  - find_path(a, b)            : đường kết nối giữa 2 node (undirected reachability)
  - subgraph_of_theme(theme)   : trích cụm con của một Theme để render lên map
  - export_json(path)          : xuất graph cho Discovery Map UI (D3) tiêu thụ

Chạy trực tiếp: `python kg.py` -> chạy 3 use case M1 trên slice Tố Nga + xuất build/graph.json
"""
from __future__ import annotations

import json
import os
import sys

import networkx as nx

from common import POC_DIR, force_utf8_stdout, load_content, load_schema

LABEL_FIELDS = ("title", "name", "text", "han_text")
SUMMARY_FIELDS = ("vn_derived_meaning", "original_meaning", "definition", "translation", "notes")


def label(node: dict) -> str:
    a = node.get("attrs", {}) or {}
    for f in LABEL_FIELDS:
        if a.get(f):
            return str(a[f])
    if a.get("definition"):
        return str(a["definition"])[:40]
    return node["id"]


def build_graph(content: dict | None = None) -> nx.DiGraph:
    content = content or load_content()
    g = nx.DiGraph()
    for n in content["nodes"]:
        g.add_node(
            n["id"],
            type=n.get("type"),
            label=label(n),
            attrs=n.get("attrs", {}),
            citation=n.get("citation"),
            verified=n.get("verified", False),
        )
    for e in content["edges"]:
        if e.get("source") in g and e.get("target") in g:
            g.add_edge(
                e["source"], e["target"],
                type=e.get("type"),
                citation=e.get("citation"),
                verified=e.get("verified", False),
            )
    return g


def lbl(g: nx.DiGraph, nid: str) -> str:
    return f"{g.nodes[nid]['label']} [{g.nodes[nid]['type']}]"


def neighborhood(g: nx.DiGraph, nid: str) -> list[tuple[str, str, str]]:
    """Trả (direction, edge_type, neighbor_id) cho mọi edge chạm nid."""
    out = []
    for _, t, d in g.out_edges(nid, data=True):
        out.append(("->", d.get("type"), t))
    for s, _, d in g.in_edges(nid, data=True):
        out.append(("<-", d.get("type"), s))
    return out


def find_path(g: nx.DiGraph, a: str, b: str) -> list[str] | None:
    """Đường ngắn nhất giữa a và b trên đồ thị vô hướng (kết nối ngữ nghĩa 2 chiều)."""
    u = g.to_undirected(as_view=True)
    try:
        return nx.shortest_path(u, a, b)
    except (nx.NetworkXNoPath, nx.NodeNotFound):
        return None


def subgraph_of_theme(g: nx.DiGraph, theme_id: str) -> nx.DiGraph:
    members = [s for s, _, d in g.in_edges(theme_id, data=True) if d.get("type") == "BELONGS_TO"]
    keep = set(members) | {theme_id}
    # kéo thêm 1 vòng lân cận của thành viên để cụm có ngữ cảnh
    for m in members:
        keep.update(g.successors(m))
        keep.update(g.predecessors(m))
    return g.subgraph(keep).copy()


def _summary(attrs: dict) -> str:
    for f in SUMMARY_FIELDS:
        if attrs.get(f):
            return str(attrs[f])
    return ""


def graph_data(g: nx.DiGraph) -> dict:
    """Dữ liệu cho Discovery Map UI (M3): kèm citation, summary, theme, cờ aha-edge."""
    schema = load_schema()
    aha_types = {et for et, spec in schema["edge_types"].items() if spec.get("aha")}
    theme_of: dict[str, str] = {}
    for s, t, d in g.edges(data=True):
        if d.get("type") == "BELONGS_TO" and g.nodes[t].get("type") == "Theme":
            theme_of.setdefault(s, t)
    nodes = [{
        "id": n, "type": d["type"], "label": d["label"], "verified": d["verified"],
        "citation": d.get("citation"), "summary": _summary(d.get("attrs", {}) or {}),
        "theme": theme_of.get(n),
    } for n, d in g.nodes(data=True)]
    links = [{
        "source": s, "target": t, "type": d["type"],
        "verified": d["verified"], "aha": d.get("type") in aha_types,
    } for s, t, d in g.edges(data=True)]
    return {"nodes": nodes, "links": links}


def export_json(g: nx.DiGraph, path: str) -> None:
    data = graph_data(g)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    # Bản .js cho web app M3 (load được từ file:// không vướng CORS)
    js_path = os.path.join(os.path.dirname(path), "graph_data.js")
    with open(js_path, "w", encoding="utf-8") as f:
        f.write("window.KG_DATA = ")
        json.dump(data, f, ensure_ascii=False)
        f.write(";\n")


def demo(g: nx.DiGraph) -> None:
    print("=" * 64)
    print("M1 DEMO — slice Tố Nga ·", g.number_of_nodes(), "node,", g.number_of_edges(), "edge")
    print("=" * 64)

    print("\n[UC1] Node nào kết nối trực tiếp với Tố Nga?")
    for direction, et, nb in neighborhood(g, "to_nga"):
        arrow = f"--{et}-->" if direction == "->" else f"<--{et}--"
        print(f"   Tố Nga {arrow} {lbl(g, nb)}")

    print("\n[UC2] Có đường nào từ câu Kiều -> Hồ Xuân Hương không? Qua đâu?")
    path = find_path(g, "verse_0015", "ho_xuan_huong")
    if path:
        print("   Tìm thấy:")
        for x, y in zip(path, path[1:]):
            conn = f"--{g[x][y]['type']}-->" if g.has_edge(x, y) else f"<--{g[y][x]['type']}--"
            print(f"   • {g.nodes[x]['label']}  {conn}  {g.nodes[y]['label']}")
        print("   => Đây chính là 'aha edge': một câu Kiều dẫn tới Hồ Xuân Hương qua điển Tố Nga.")
    else:
        print("   (không có đường)")

    print("\n[UC3] Lấy cụm 'Mỹ nhân trong thơ Nôm' để hiển thị:")
    sub = subgraph_of_theme(g, "my_nhan_tho_nom")
    print(f"   cụm gồm {sub.number_of_nodes()} node, {sub.number_of_edges()} edge:")
    for n in sub.nodes:
        print(f"     - {lbl(sub, n)}")


def main() -> int:
    force_utf8_stdout()
    g = build_graph()
    demo(g)
    out = os.path.join(POC_DIR, "build", "graph.json")
    export_json(g, out)
    print(f"\n✓ Đã xuất graph cho Discovery Map UI -> {os.path.relpath(out, POC_DIR)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
