"""M2 — Content & Retrieval (RAG).

POC mode: retrieval chạy OFFLINE, KHÔNG cần API key.
- Lexical: BM25 thuần Python trên 'document' mỗi node (gộp attrs + citation + type).
- 'Semantic': STUB bằng token-set overlap (Jaccard) — KHÔNG phải embeddings thật.
  Bản thật (MVP) thay bằng multilingual-e5-large + Qdrant (xem plan.md).
- Hybrid = alpha*lexical_norm + (1-alpha)*semantic_stub.
- Mỗi kết quả kèm citation (M2: citation tracking).

Chạy: python rag.py  -> demo vài truy vấn trên slice hiện có.
"""
from __future__ import annotations

import math
import re
import sys

from common import force_utf8_stdout, load_content
from embeddings import cosine, get_embedder, l2_normalize

LABEL_FIELDS = ("title", "name", "text", "han_text", "definition")

# Hư từ tiếng Việt — lọc khỏi TRUY VẤN để tránh khớp giả trên 'có/từ/là/gì...'
STOPWORDS = {
    "là", "gì", "của", "và", "có", "từ", "bao", "giờ", "một", "những", "các",
    "cho", "khi", "nào", "ai", "ở", "đâu", "nghĩa", "thì", "mà", "này", "đó",
    "được", "trong", "với", "cái", "sao", "như", "thế", "ra", "vào", "còn",
    "đã", "sẽ", "về", "hay", "vì", "bị", "đến",
}


def tokenize(text: str) -> list[str]:
    return re.findall(r"\w+", (text or "").lower(), flags=re.UNICODE)


def label_of(node: dict) -> str:
    a = node.get("attrs", {}) or {}
    for f in LABEL_FIELDS:
        if a.get(f):
            return str(a[f])
    return node.get("id", "?")


def node_document(node: dict) -> str:
    a = node.get("attrs", {}) or {}
    parts = [str(v) for v in a.values() if v]
    parts.append(node.get("citation", "") or "")
    parts.append(node.get("type", "") or "")
    return " ".join(parts)


class Retriever:
    """BM25 (lexical) + token-overlap (semantic stub) trên các node."""

    def __init__(self, content: dict | None = None, k1: float = 1.5, b: float = 0.75):
        content = content or load_content()
        self.nodes = {n["id"]: n for n in content["nodes"] if n.get("id")}
        self.k1, self.b = k1, b
        self.docs = {nid: tokenize(node_document(n)) for nid, n in self.nodes.items()}
        self.doclen = {nid: len(t) for nid, t in self.docs.items()}
        self.N = len(self.docs)
        self.avgdl = sum(self.doclen.values()) / self.N if self.N else 0.0
        self.df: dict[str, int] = {}
        self.tf: dict[str, dict[str, int]] = {}
        for nid, toks in self.docs.items():
            counts: dict[str, int] = {}
            for t in toks:
                counts[t] = counts.get(t, 0) + 1
            self.tf[nid] = counts
            for t in counts:
                self.df[t] = self.df.get(t, 0) + 1
        # RAG-thật: có embedder -> vector hóa node (passage); None -> lùi token-overlap
        self.embedder = get_embedder()
        self.node_vec: dict[str, list[float]] = {}
        if self.embedder:
            ids = list(self.nodes)
            vs = self.embedder.passages([node_document(self.nodes[i]) for i in ids])
            self.node_vec = {i: l2_normalize(v) for i, v in zip(ids, vs)}

    def _idf(self, t: str) -> float:
        n = self.df.get(t, 0)
        return math.log(1 + (self.N - n + 0.5) / (n + 0.5))

    def _bm25(self, q_tokens: list[str], nid: str) -> float:
        tf, dl = self.tf[nid], self.doclen[nid]
        score = 0.0
        for t in q_tokens:
            f = tf.get(t, 0)
            if not f:
                continue
            denom = f + self.k1 * (1 - self.b + self.b * dl / self.avgdl) if self.avgdl else f
            score += self._idf(t) * (f * (self.k1 + 1)) / denom
        return score

    @staticmethod
    def _semantic_stub(q_set: set[str], doc_set: set[str]) -> float:
        if not q_set or not doc_set:
            return 0.0
        return len(q_set & doc_set) / len(q_set | doc_set)

    def search(self, query: str, k: int = 5, alpha: float = 0.7) -> list[dict]:
        q = tokenize(query)
        content_q = [t for t in q if t not in STOPWORDS]
        q = content_q or q  # nếu toàn hư từ thì giữ nguyên để không rỗng
        q_set = set(q)
        lex = {nid: self._bm25(q, nid) for nid in self.nodes}
        max_lex = max(lex.values()) if lex else 0.0
        qvec = l2_normalize(self.embedder.query(query)) if self.embedder else None
        results = []
        for nid, node in self.nodes.items():
            lex_norm = (lex[nid] / max_lex) if max_lex else 0.0
            if self.embedder:
                sem = max(0.0, cosine(qvec, self.node_vec[nid]))   # semantic THẬT (e5)
            else:
                sem = self._semantic_stub(q_set, set(self.docs[nid]))  # fallback
            score = alpha * lex_norm + (1 - alpha) * sem
            if score > 0:
                results.append({
                    "id": nid, "score": round(score, 4),
                    "type": node.get("type"), "label": label_of(node),
                    "citation": node.get("citation"), "node": node,
                })
        results.sort(key=lambda r: r["score"], reverse=True)
        return results[:k]


def main() -> int:
    force_utf8_stdout()
    r = Retriever()
    mode = "e5-semantic" if r.embedder else "overlap-stub"
    print(f"== M2 RAG demo · {r.N} node ·  hybrid = 0.7*BM25 + 0.3*{mode} ==")
    for q in ["tố nga nghĩa là gì", "điển bể dâu", "nghiêng nước nghiêng thành", "Hồ Xuân Hương"]:
        print(f"\n[Q] {q}")
        for h in r.search(q, k=3):
            print(f"   {h['score']:.3f}  {h['label']} [{h['type']}]  ·  {h['citation']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
