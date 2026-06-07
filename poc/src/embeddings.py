"""Embedding cho RAG-thật (M2) + lớp semantic của discover (Edge Discovery).

Pluggable đúng pattern Stub/Claude:
- get_embedder() -> E5Embedder NẾU `sentence-transformers` + model tải được; else None.
- None -> rag.py lùi về token-overlap (KHÔNG regress); discover.py chạy structural-only.
- E5   -> embeddings THẬT (multilingual-e5-large) -> bật semantic cho cả M2 lẫn discover.

Vector index: cosine in-memory thuần Python (đủ POC; MVP -> Qdrant).
e5 cần prefix 'query:' / 'passage:'. KHÔNG cần API key, nhưng cần cài + tải model (~GB):
xem poc/requirements-rag.txt.
"""
from __future__ import annotations

import math
import os


def l2_normalize(v: list[float]) -> list[float]:
    n = math.sqrt(sum(x * x for x in v)) or 1.0
    return [x / n for x in v]


def cosine(a: list[float], b: list[float]) -> float:
    """Cosine cho 2 vector ĐÃ chuẩn hóa L2 (= dot)."""
    return sum(x * y for x, y in zip(a, b))


class VectorIndex:
    """Cosine top-k in-memory; vector lưu ở dạng đã chuẩn hóa L2."""

    def __init__(self):
        self.ids: list[str] = []
        self.vecs: list[list[float]] = []

    def add(self, _id: str, vec: list[float]) -> None:
        self.ids.append(_id)
        self.vecs.append(l2_normalize(vec))

    def search(self, qvec: list[float], k: int = 5):
        q = l2_normalize(qvec)
        scored = [(cosine(q, v), i) for i, v in zip(self.ids, self.vecs)]
        scored.sort(reverse=True)
        return [(i, s) for s, i in scored[:k]]


class E5Embedder:
    name = "multilingual-e5-large"

    def __init__(self, model: str | None = None):
        from sentence_transformers import SentenceTransformer  # nặng -> lazy import
        self._m = SentenceTransformer(model or os.environ.get("E5_MODEL", "intfloat/multilingual-e5-large"))

    def _encode(self, texts: list[str]) -> list[list[float]]:
        vecs = self._m.encode(texts, normalize_embeddings=True)
        return [[float(x) for x in row] for row in vecs]

    def passages(self, texts: list[str]) -> list[list[float]]:
        return self._encode([f"passage: {t}" for t in texts])

    def query(self, text: str) -> list[float]:
        return self._encode([f"query: {text}"])[0]


def get_embedder(verbose: bool = True):
    """Embedder thật nếu sẵn sàng; None nếu chưa (in thông báo như get_llm)."""
    try:
        emb = E5Embedder()
        if verbose:
            print(f"(i) Embedder: {emb.name} — semantic THẬT")
        return emb
    except Exception as e:
        if verbose:
            print(f"(!) Chưa có embedder thật ({type(e).__name__}) -> dùng token-overlap. "
                  "Cài: pip install -r poc/requirements-rag.txt")
        return None
