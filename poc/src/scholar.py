"""M4 — Scholar Agent: RAG Q&A có citation, adaptive depth.

LLM tách sau một interface, đổi được mà không sửa Scholar:
- StubLLM (mặc định, OFFLINE): trả lời tất định từ context RAG — KHÔNG 'sinh' gì.
  Dùng để test đường ống khi CHƯA có API key.
- ClaudeLLM: Anthropic SDK, model 'claude-sonnet-4-6' (Đặc tả M4: Scholar = Claude Sonnet).
  Tự kích hoạt khi có ANTHROPIC_API_KEY (+ đã cài `anthropic`).

Nguyên tắc M4:
- Citation enforcement: không có node liên quan -> từ chối, KHÔNG bịa.
- Adaptive depth: basic (tiếng Việt, ẩn chữ Hán) / deep (kèm Hán gốc + nguồn).
- Fact lấy từ M2 (RAG). Verify do M9 (Guard) đảm nhiệm sau.

Chạy: python scholar.py
"""
from __future__ import annotations

import os
import sys
import textwrap

from common import force_utf8_stdout
from rag import Retriever

SCHOLAR_SYSTEM = textwrap.dedent("""\
    Bạn là "Học giả" — trợ lý giải thích điển tích và văn học cổ điển Việt Nam.
    Quy tắc bắt buộc:
    - CHỈ dùng thông tin trong CONTEXT. Tuyệt đối không bịa.
    - Mọi khẳng định phải kèm nguồn (citation) lấy từ context.
    - Nếu context không đủ, nói rõ "không đủ dữ liệu" thay vì suy đoán.
    - basic = tiếng Việt đơn giản, KHÔNG hiện chữ Hán; deep = kèm Hán gốc và nguồn.
""")


class StubLLM:
    """Offline: KHÔNG gọi mô hình. Trả lời tất định từ hit tốt nhất — chứng minh đường ống."""
    name = "StubLLM (offline)"

    @staticmethod
    def _explain(node: dict) -> str | None:
        a = node.get("attrs", {}) or {}
        return (a.get("vn_derived_meaning") or a.get("original_meaning")
                or a.get("definition") or a.get("translation"))

    def answer(self, question: str, hits: list[dict], depth: str) -> str:
        # Ưu tiên node CÓ định nghĩa (Allusion/Concept/Source) hơn câu thơ trùng chữ.
        chosen = next((h for h in hits if self._explain(h["node"])), hits[0])
        a = chosen["node"].get("attrs", {}) or {}
        body = self._explain(chosen["node"]) or chosen["label"]
        out = f"[STUB offline] {chosen['label']}: {body}"
        if depth == "deep" and a.get("han_text"):
            out += f"  (Hán: {a['han_text']})"
        related = ", ".join(h["label"] for h in hits if h["id"] != chosen["id"])
        if related:
            out += f"\nLiên quan: {related}"
        return out


class ClaudeLLM:
    """Anthropic SDK — model claude-sonnet-4-6 (theo Đặc tả M4)."""
    name = "Claude (claude-sonnet-4-6)"
    MODEL = "claude-sonnet-4-6"

    def __init__(self):
        import anthropic  # lazy import: chỉ cần khi thật sự dùng
        self._client = anthropic.Anthropic()  # đọc ANTHROPIC_API_KEY từ env

    def answer(self, question: str, hits: list[dict], depth: str) -> str:
        context = "\n".join(
            f"- [{h['label']}] "
            + "; ".join(f"{k}: {v}" for k, v in (h["node"].get("attrs", {}) or {}).items()
                        if v and not (depth == "basic" and k == "han_text"))
            + f"  (Nguồn: {h['node'].get('citation')})"
            for h in hits
        )
        user = (f"CÂU HỎI: {question}\nĐỘ SÂU: {depth}\n\n"
                f"CONTEXT:\n{context}\n\nTrả lời ngắn gọn, kèm nguồn.")
        resp = self._client.messages.create(
            model=self.MODEL,
            max_tokens=1024,
            system=SCHOLAR_SYSTEM,
            messages=[{"role": "user", "content": user}],
        )
        return next((b.text for b in resp.content if b.type == "text"), "")


def get_llm():
    if os.environ.get("ANTHROPIC_API_KEY"):
        try:
            llm = ClaudeLLM()
            print(f"(i) Dùng {llm.name}")
            return llm
        except Exception as e:  # SDK chưa cài / lỗi khởi tạo
            print(f"(!) Không khởi tạo được ClaudeLLM ({e}) -> StubLLM offline.")
    else:
        print("(!) Chưa có ANTHROPIC_API_KEY -> StubLLM offline (chỉ test đường ống).")
    return StubLLM()


class Scholar:
    def __init__(self, retriever: Retriever | None = None, llm=None):
        self.r = retriever or Retriever()
        self.llm = llm or get_llm()

    def answer(self, question: str, depth: str = "basic", k: int = 4) -> str:
        hits = self.r.search(question, k=k)
        if not hits or hits[0]["score"] < 0.35:
            return "Không đủ dữ liệu để trả lời tự tin — câu hỏi có thể nằm ngoài phạm vi slice hiện tại (chưa có node liên quan)."
        out = self.llm.answer(question, hits, depth)
        # Citation enforcement: đảm bảo luôn có nguồn ở output
        if "Nguồn" not in out and "nguồn" not in out:
            cites = "; ".join(sorted({h["node"].get("citation", "") for h in hits if h["node"].get("citation")}))
            out += f"\nNguồn: {cites}"
        return out


def main() -> int:
    force_utf8_stdout()
    sch = Scholar()
    print("=" * 64)
    tests = [
        ("Tố nga nghĩa là gì?", "basic"),
        ("Tố nga nghĩa là gì?", "deep"),
        ("Điển nghiêng nước nghiêng thành là gì?", "deep"),
        ("Món phở có từ bao giờ?", "basic"),  # ngoài KG -> kỳ vọng yếu/không đủ dữ liệu
    ]
    for q, depth in tests:
        print(f"\n[Q · {depth}] {q}")
        print(sch.answer(q, depth=depth))
    return 0


if __name__ == "__main__":
    sys.exit(main())
