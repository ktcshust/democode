"""M10 — validate content authoring trước khi nạp vào KG.

Kiểm tra:
  1. node.type / edge.type hợp lệ theo schema (mvp_reserved -> bỏ qua ở mode poc)
  2. node id duy nhất
  3. required attrs đủ theo từng node type
  4. citation có & non-empty cho mọi node/edge (require_citation)
  5. edge endpoint: id tồn tại + cặp (source_type, target_type) hợp lệ
  6. quality gate: avg degree, không node cô lập, mỗi Theme có >=1 aha edge
  7. tiến độ verified (thông tin, không phải lỗi)
  8. (bonus) aha edge ALSO_USED_BY nên trỏ tác giả KHÁC tác giả đã WRITTEN_BY

Exit code != 0 nếu có lỗi (để dùng trong CI / gate trước khi load).
"""
from __future__ import annotations

import sys

from common import force_utf8_stdout, load_content, load_schema


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.info: list[str] = []

    def err(self, m: str) -> None:
        self.errors.append(m)

    def warn(self, m: str) -> None:
        self.warnings.append(m)

    def note(self, m: str) -> None:
        self.info.append(m)

    def ok(self) -> bool:
        return not self.errors


def validate(content: dict, schema: dict, mode: str = "poc") -> Report:
    r = Report()
    node_types = schema["node_types"]
    edge_types = schema["edge_types"]
    gate = schema.get("quality_gate", {})
    mvp = schema.get("mvp_reserved", {})
    mvp_nodes = set(mvp.get("node_types", []))
    mvp_edges = set(mvp.get("edge_types", []))

    nodes = content["nodes"]
    edges = content["edges"]

    # --- nodes: id duy nhất, type hợp lệ, required attrs, citation ---
    by_id: dict[str, dict] = {}
    for n in nodes:
        nid = n.get("id")
        ntype = n.get("type")
        where = f"node '{nid}' ({n.get('_file','?')})"
        if not nid:
            r.err(f"{where}: thiếu 'id'")
            continue
        if nid in by_id:
            r.err(f"node id trùng: '{nid}'")
            continue
        by_id[nid] = n

        if ntype in mvp_nodes:
            r.warn(f"{where}: node type '{ntype}' thuộc MVP-reserved, bỏ qua ở mode={mode}")
            continue
        if ntype not in node_types:
            r.err(f"{where}: node type '{ntype}' không có trong schema")
            continue

        attrs = n.get("attrs", {}) or {}
        for req in node_types[ntype].get("required", []):
            if req not in attrs or attrs[req] in (None, ""):
                r.err(f"{where}: thiếu required attr '{req}' của type {ntype}")

        if gate.get("require_citation") and not (n.get("citation") or "").strip():
            r.err(f"{where}: thiếu citation")

    # --- edges: type hợp lệ, endpoint tồn tại + đúng cặp type, citation ---
    for e in edges:
        et = e.get("type")
        s, t = e.get("source"), e.get("target")
        where = f"edge {s} -{et}-> {t} ({e.get('_file','?')})"

        if et in mvp_edges:
            r.warn(f"{where}: edge type '{et}' thuộc MVP-reserved, bỏ qua ở mode={mode}")
            continue
        if et not in edge_types:
            r.err(f"{where}: edge type '{et}' không có trong schema")
            continue
        if s not in by_id:
            r.err(f"{where}: source '{s}' không tồn tại")
        if t not in by_id:
            r.err(f"{where}: target '{t}' không tồn tại")
        if s not in by_id or t not in by_id:
            continue

        st, tt = by_id[s].get("type"), by_id[t].get("type")
        allowed = [tuple(p) for p in edge_types[et].get("endpoints", [])]
        if (st, tt) not in allowed:
            r.err(f"{where}: cặp ({st} -> {tt}) không hợp lệ cho {et}; cho phép: {allowed}")

        if gate.get("require_citation") and not (e.get("citation") or "").strip():
            r.err(f"{where}: thiếu citation")

    # --- quality gate: degree / isolated ---
    deg: dict[str, int] = {nid: 0 for nid in by_id}
    poc_edges = [e for e in edges if e.get("type") not in mvp_edges]
    for e in poc_edges:
        if e.get("source") in deg:
            deg[e["source"]] += 1
        if e.get("target") in deg:
            deg[e["target"]] += 1

    n_poc_nodes = sum(1 for n in nodes if n.get("type") not in mvp_nodes and n.get("id"))
    if n_poc_nodes:
        avg = 2 * len(poc_edges) / n_poc_nodes
        min_avg = gate.get("min_avg_degree", 0)
        msg = f"edge density: avg degree = {avg:.2f} (mục tiêu >= {min_avg}); {len(poc_edges)} edge / {n_poc_nodes} node"
        (r.note if avg >= min_avg else r.warn)(msg)

    if gate.get("forbid_isolated"):
        for nid, d in deg.items():
            if d == 0:
                r.err(f"node cô lập (0 edge): '{nid}'")

    # --- aha edge per theme ---
    if gate.get("aha_edge_per_theme"):
        aha_types = {et for et, spec in edge_types.items() if spec.get("aha")}
        themes = [nid for nid, n in by_id.items() if n.get("type") == "Theme"]
        members: dict[str, set[str]] = {th: set() for th in themes}
        for e in poc_edges:
            if e.get("type") == "BELONGS_TO" and e.get("target") in members:
                members[e["target"]].add(e["source"])
        aha_touched: set[str] = set()
        for e in poc_edges:
            if e.get("type") in aha_types:
                aha_touched.add(e.get("source"))
                aha_touched.add(e.get("target"))
        for th in themes:
            if not (members[th] & aha_touched):
                r.warn(f"Theme '{th}': chưa có aha edge (ALSO_USED_BY/CONTRASTS_WITH) chạm thành viên cụm")

    # --- bonus: ALSO_USED_BY nên trỏ tác giả khác tác giả gốc ---
    # map: allusion -> tác giả gốc (qua verse USES_ALLUSION + work CONTAINS verse + work WRITTEN_BY author)
    verse_of_allusion: dict[str, set[str]] = {}
    for e in poc_edges:
        if e.get("type") == "USES_ALLUSION":
            verse_of_allusion.setdefault(e["target"], set()).add(e["source"])
    work_of_verse: dict[str, set[str]] = {}
    for e in poc_edges:
        if e.get("type") == "CONTAINS":
            work_of_verse.setdefault(e["target"], set()).add(e["source"])
    author_of_work: dict[str, set[str]] = {}
    for e in poc_edges:
        if e.get("type") == "WRITTEN_BY":
            author_of_work.setdefault(e["source"], set()).add(e["target"])
    for e in poc_edges:
        if e.get("type") == "ALSO_USED_BY":
            allusion, other_author = e.get("source"), e.get("target")
            origin_authors: set[str] = set()
            for v in verse_of_allusion.get(allusion, set()):
                for w in work_of_verse.get(v, set()):
                    origin_authors |= author_of_work.get(w, set())
            if other_author in origin_authors:
                r.warn(
                    f"aha edge yếu: ALSO_USED_BY trỏ '{other_author}' đúng là tác giả gốc của điển "
                    f"'{allusion}' — nên trỏ tác giả KHÁC để tạo khám phá"
                )

    # --- verified progress ---
    nv = sum(1 for n in nodes if n.get("verified") is True)
    ev = sum(1 for e in edges if e.get("verified") is True)
    r.note(f"expert-verified: node {nv}/{len(nodes)}, edge {ev}/{len(edges)} (mục tiêu POC: 100%)")
    unver = [n["id"] for n in nodes if n.get("verified") is not True]
    needs_check = [
        f"{e.get('source')}-{e.get('type')}->{e.get('target')}"
        for e in edges
        if "CẦN KIỂM CHỨNG" in (e.get("citation") or "")
    ]
    if unver:
        r.note(f"node chưa verified ({len(unver)}): {', '.join(unver)}")
    if needs_check:
        r.warn(f"edge CẦN KIỂM CHỨNG ({len(needs_check)}): {', '.join(needs_check)}")

    return r


def main() -> int:
    force_utf8_stdout()
    schema = load_schema()
    content = load_content()
    r = validate(content, schema)

    def block(title: str, items: list[str], symbol: str) -> None:
        if items:
            print(f"\n{title} ({len(items)}):")
            for m in items:
                print(f"  {symbol} {m}")

    print(f"== Validate content: {len(content['nodes'])} node, {len(content['edges'])} edge ==")
    block("LỖI", r.errors, "✗")
    block("CẢNH BÁO", r.warnings, "!")
    block("THÔNG TIN", r.info, "·")
    print("\n" + ("✅ PASS — không có lỗi (còn cảnh báo cần theo dõi)." if r.ok()
                   else f"❌ FAIL — {len(r.errors)} lỗi cần sửa trước khi load."))
    return 0 if r.ok() else 1


if __name__ == "__main__":
    sys.exit(main())
