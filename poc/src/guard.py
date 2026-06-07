"""M9 — Guard Agent: gác cổng độ chính xác trước khi output tới người dùng.

Lõi TẤT ĐỊNH (offline, KHÔNG cần API key) — đây là phần Guard chạy được ngay:
  - check_node: entity có thật trong KG không?
  - check_edge: quan hệ (source -TYPE-> target) có đúng trong KG không (đúng chiều, đúng loại)?
  - citation: lấy/đối chiếu nguồn từ KG.
  - verified: cờ cảnh báo "chưa kiểm chứng" (gắn GATE T1.2) — KHÔNG phải lỗi fact, mà là việc chờ expert.

Phần cần LLM (cắm Claude Haiku khi có ANTHROPIC_API_KEY): bóc claim từ VĂN XUÔI,
phát hiện anachronism/hallucination dạng diễn giải. Offline thì bỏ qua phần này (báo rõ).

Acceptance (Đặc tả M9): bắt >= 90% lỗi fact cố tình cài vào test set — đo ở __main__
cho LỚP lỗi cấu trúc (node/edge bịa, sai chiều, sai loại).

Chạy: python guard.py
"""
from __future__ import annotations

import os
import sys
from dataclasses import dataclass

from common import force_utf8_stdout
from kg import build_graph


@dataclass
class Verdict:
    ok: bool            # False = phát hiện lỗi fact (bịa / không khớp KG)
    warn: bool          # True = grounded nhưng chưa verified (chờ expert)
    reason: str
    citation: str | None = None

    def label(self) -> str:
        if not self.ok:
            return "✗ FAIL"
        return "! WARN" if self.warn else "✓ PASS"


class Guard:
    def __init__(self, g=None):
        self.g = g or build_graph()

    # ---- lõi tất định ----
    def check_node(self, nid: str) -> Verdict:
        if nid not in self.g:
            return Verdict(False, False, f"node '{nid}' KHÔNG có trong KG (có thể bịa)")
        d = self.g.nodes[nid]
        return Verdict(True, not d["verified"],
                       "khớp KG" + ("" if d["verified"] else "; chưa kiểm chứng"),
                       d.get("citation"))

    def check_edge(self, s: str, etype: str, t: str) -> Verdict:
        if s not in self.g:
            return Verdict(False, False, f"source '{s}' không có trong KG")
        if t not in self.g:
            return Verdict(False, False, f"target '{t}' không có trong KG")
        if self.g.has_edge(s, t) and self.g[s][t].get("type") == etype:
            d = self.g[s][t]
            return Verdict(True, not d["verified"],
                           "khớp KG" + ("" if d["verified"] else "; chưa kiểm chứng"),
                           d.get("citation"))
        # endpoint có thật nhưng quan hệ không có / sai chiều / sai loại
        if self.g.has_edge(t, s) and self.g[t][s].get("type") == etype:
            return Verdict(False, False, f"sai CHIỀU: KG chỉ có {t} -{etype}-> {s}")
        return Verdict(False, False, f"KG KHÔNG có quan hệ {s} -{etype}-> {t} (có thể bịa/sai loại)")

    def check_claim(self, claim: dict) -> Verdict:
        if claim.get("kind") == "node":
            return self.check_node(claim["id"])
        if claim.get("kind") == "edge":
            return self.check_edge(claim["source"], claim["type"], claim["target"])
        return Verdict(False, False, f"claim không hợp lệ: {claim}")

    # ---- kiểm tra output của Scholar (theo node nó dùng) ----
    def check_grounding(self, node_ids: list[str]) -> tuple[bool, list[Verdict]]:
        vs = [self.check_node(n) for n in node_ids]
        return all(v.ok for v in vs), vs

    # ---- phần cần LLM (cắm Haiku khi có key) ----
    def factcheck_prose(self, statement: str, context: str) -> str | None:
        """Bóc claim & đối chiếu văn xuôi với KG. Cần Claude Haiku — offline trả None."""
        if not os.environ.get("ANTHROPIC_API_KEY"):
            return None
        try:
            import anthropic
        except Exception:
            return None
        client = anthropic.Anthropic()
        resp = client.messages.create(
            model="claude-haiku-4-5",   # Đặc tả M9: Guard = Claude Haiku (nhanh, rẻ)
            max_tokens=512,
            system=("Bạn là Guard fact-check. Chỉ dựa vào CONTEXT (trích từ KG). "
                    "Trả lời: OK nếu phát biểu khớp context; FLAG: <lý do> nếu sai/không có căn cứ. "
                    "Không dùng kiến thức ngoài context."),
            messages=[{"role": "user", "content": f"PHÁT BIỂU: {statement}\n\nCONTEXT:\n{context}"}],
        )
        return next((b.text for b in resp.content if b.type == "text"), "")


# --- test set: 5 claim ĐÚNG + 5 claim CỐ TÌNH SAI (lớp lỗi cấu trúc) ---
TEST_SET = [
    # đúng (kỳ vọng PASS) ---------------------------------------------------
    ({"kind": "node", "id": "to_nga"}, True),
    ({"kind": "edge", "source": "to_nga", "type": "DERIVED_FROM", "target": "hang_nga"}, True),
    ({"kind": "edge", "source": "verse_0015", "type": "USES_ALLUSION", "target": "to_nga"}, True),
    ({"kind": "node", "id": "nguyen_du"}, True),
    ({"kind": "edge", "source": "truyen_kieu", "type": "WRITTEN_BY", "target": "nguyen_du"}, True),
    # sai (kỳ vọng FAIL) ----------------------------------------------------
    ({"kind": "node", "id": "ly_bach"}, False),                                                  # node bịa
    ({"kind": "edge", "source": "to_nga", "type": "DERIVED_FROM", "target": "ly_bach"}, False),  # target bịa
    ({"kind": "edge", "source": "to_nga", "type": "WRITTEN_BY", "target": "ho_xuan_huong"}, False),  # quan hệ bịa
    ({"kind": "edge", "source": "hang_nga", "type": "DERIVED_FROM", "target": "to_nga"}, False),  # sai chiều
    ({"kind": "edge", "source": "nguyen_du", "type": "CONTRASTS_WITH", "target": "ho_xuan_huong"}, False),  # bịa
]


def main() -> int:
    force_utf8_stdout()
    guard = Guard()

    print("=" * 64)
    print("M9 GUARD — fact-check cấu trúc đối chiếu KG (offline)")
    print("=" * 64)

    caught = total_bad = passed_good = total_good = 0
    for claim, expected_true in TEST_SET:
        v = guard.check_claim(claim)
        desc = claim.get("id") or f"{claim.get('source')} -{claim.get('type')}-> {claim.get('target')}"
        print(f"  {v.label():8} {desc:48} {v.reason}")
        if expected_true:
            total_good += 1
            passed_good += int(v.ok)
        else:
            total_bad += 1
            caught += int(not v.ok)

    rate = caught / total_bad if total_bad else 0
    print(f"\nBắt lỗi cố tình (cấu trúc): {caught}/{total_bad} = {rate:.0%}  "
          f"(mục tiêu Đặc tả M9 ≥ 90%) -> {'ĐẠT' if rate >= 0.9 else 'CHƯA ĐẠT'}")
    print(f"Claim đúng không bị báo nhầm: {passed_good}/{total_good}")

    # Guard trên output Scholar (các node RAG trả về đều có thật -> PASS, nhưng WARN chưa verified)
    print("\n[Guard trên grounding của Scholar] node dùng: to_nga, hang_nga, ve_dep_ly_tuong")
    ok, vs = guard.check_grounding(["to_nga", "hang_nga", "ve_dep_ly_tuong"])
    for nid, v in zip(["to_nga", "hang_nga", "ve_dep_ly_tuong"], vs):
        print(f"   {v.label():8} {nid:18} {v.reason}")
    print(f"   => Grounding {'OK (không bịa)' if ok else 'CÓ LỖI'} — nhưng còn WARN: chờ chuyên gia (GATE T1.2).")

    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("\n(!) Chưa có ANTHROPIC_API_KEY -> bỏ qua fact-check VĂN XUÔI (cần Claude Haiku).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
