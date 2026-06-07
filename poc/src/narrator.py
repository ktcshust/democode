"""M5 — Narrator / NPC: biến giải thích khô khan thành đối thoại có persona.

- Fact lấy từ KG (grounded) -> KHÔNG bịa; M9 Guard verify lại được.
- Mỗi NPC có giọng riêng + tạo 'curiosity hook' dẫn sang node lân cận
  (ưu tiên đi qua AHA edge -> chính là cú dẫn tới Hồ Xuân Hương).
- StubLLM offline (mẫu theo persona) mặc định; ClaudeLLM (claude-haiku-4-5 —
  Narrator rẻ/nhanh theo phân tích chi phí Đặc tả §6) khi có ANTHROPIC_API_KEY.

Chạy: python narrator.py
"""
from __future__ import annotations

import os
import sys

from common import force_utf8_stdout
from kg import build_graph
from rag import Retriever

AHA_TYPES = {"ALSO_USED_BY", "CONTRASTS_WITH"}
SUMMARY_FIELDS = ("vn_derived_meaning", "original_meaning", "definition", "translation", "notes")

PERSONAS = {
    "co_thu_sinh": {
        "name": "Cô thư sinh",
        "voice": "một cô thư sinh trẻ, lanh lợi, mê văn chương, hay rủ rê tò mò",
        "open": "Đây này, “{label}” — {fact}",
        "hook": "Mà nói nhỏ nghe: chuyện “{target}” cũng dính dáng đấy. Muốn nghe không?",
    },
    "ong_lao_cau_ca": {
        "name": "Ông lão câu cá",
        "voice": "một ông lão câu cá bên sông, nói chậm rãi, thích đố và gợi mở",
        "open": "Hà hà... “{label}” à. {fact}",
        "hook": "Thế con có tò mò vì sao “{target}” lại dính tới đây không?",
    },
    "ba_ban_hang": {
        "name": "Bà bán hàng",
        "voice": "một bà bán hàng nước đầu chợ, xởi lởi, chuyện nọ xọ chuyện kia",
        "open": "“{label}” hở? {fact}",
        "hook": "Ấy, mà còn vụ “{target}” nữa cơ, ngồi xuống bà kể cho...",
    },
}


class StubLLM:
    name = "StubLLM (offline)"

    def say(self, persona, label, fact, target):
        p = PERSONAS[persona]
        line = p["open"].format(label=label, fact=fact or "chuyện này dài lắm")
        if target:
            line += " " + p["hook"].format(target=target)
        return f"[{p['name']}] {line}"


class ClaudeLLM:
    name = "Claude (claude-haiku-4-5)"
    MODEL = "claude-haiku-4-5"   # Đặc tả M9/§6: Narrator dùng model nhỏ/rẻ

    def __init__(self):
        import anthropic
        self._c = anthropic.Anthropic()

    def say(self, persona, label, fact, target):
        p = PERSONAS[persona]
        sys_p = (f"Bạn nhập vai {p['voice']}. Giới thiệu “{label}” bằng 1–2 câu IN-CHARACTER. "
                 f"CHỈ dùng FACT cho trước, TUYỆT ĐỐI không bịa, không giảng giải dài dòng."
                 + (f" Kết bằng một câu gợi tò mò dẫn người nghe sang “{target}”." if target else ""))
        r = self._c.messages.create(
            model=self.MODEL, max_tokens=300, system=sys_p,
            messages=[{"role": "user", "content": f"FACT: {fact or '(không có dữ liệu)'}"}],
        )
        return f"[{p['name']}] " + next((b.text for b in r.content if b.type == "text"), "")


def get_llm():
    if os.environ.get("ANTHROPIC_API_KEY"):
        try:
            llm = ClaudeLLM(); print(f"(i) Dùng {llm.name}"); return llm
        except Exception as e:
            print(f"(!) ClaudeLLM lỗi ({e}) -> StubLLM offline.")
    else:
        print("(!) Chưa có ANTHROPIC_API_KEY -> StubLLM offline.")
    return StubLLM()


class Narrator:
    def __init__(self, g=None, retriever=None, llm=None):
        self.g = g or build_graph()
        self.r = retriever or Retriever()
        self.llm = llm or get_llm()

    def _fact(self, nid: str) -> str:
        a = self.g.nodes[nid].get("attrs", {}) or {}
        for f in SUMMARY_FIELDS:
            if a.get(f):
                return str(a[f])
        return ""

    def _hook_target(self, nid: str) -> str | None:
        incident = list(self.g.out_edges(nid, data=True)) + list(self.g.in_edges(nid, data=True))
        # ưu tiên neighbor đi qua AHA edge (kết nối bất ngờ)
        for s, t, d in incident:
            if d.get("type") in AHA_TYPES:
                other = t if s == nid else s
                return self.g.nodes[other]["label"]
        for nb in list(self.g.successors(nid)) + list(self.g.predecessors(nid)):
            return self.g.nodes[nb]["label"]
        return None

    def introduce(self, nid: str, persona: str = "co_thu_sinh") -> str:
        if nid not in self.g:
            return "(không có node)"
        return self.llm.say(persona, self.g.nodes[nid]["label"], self._fact(nid), self._hook_target(nid))

    def respond(self, question: str, persona: str = "co_thu_sinh") -> str:
        hits = self.r.search(question, k=3)
        if not hits or hits[0]["score"] < 0.35:
            return f"[{PERSONAS[persona]['name']}] Chuyện đó tôi chưa tỏ tường, để hỏi lại đã nhé..."
        return self.introduce(hits[0]["id"], persona)


def main() -> int:
    force_utf8_stdout()
    nar = Narrator()
    from guard import Guard
    guard = Guard(nar.g)

    print("=" * 64)
    print("M5 NARRATOR / NPC — cùng giới thiệu node 'Tố Nga' qua 3 persona")
    print("=" * 64)
    for p in PERSONAS:
        print("\n" + nar.introduce("to_nga", p))

    v = guard.check_node("to_nga")
    print(f"\n[M9 Guard] thoại NPC bám fact node 'to_nga': {v.label()} — {v.reason}")
    print("   => không sai fact (grounded); còn WARN: chờ chuyên gia (GATE T1.2).")

    print("\n[NPC trả lời câu hỏi in-world]")
    print(nar.respond("nghiêng nước nghiêng thành là gì", "ong_lao_cau_ca"))
    print(nar.respond("món phở có từ bao giờ", "ba_ban_hang"))  # ngoài KG -> né khéo, không bịa

    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("\n(!) Offline StubLLM — có key sẽ dùng claude-haiku-4-5 cho thoại tự nhiên hơn.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
