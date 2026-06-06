"""Loaders dùng chung cho M10/M1: đọc schema và content (YAML)."""
from __future__ import annotations

import glob
import os
import sys
from typing import Any

import yaml


def force_utf8_stdout() -> None:
    """Console Windows mặc định cp1252 -> ép UTF-8 để in tiếng Việt/Hán."""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
        except Exception:
            pass

POC_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHEMA_PATH = os.path.join(POC_DIR, "schema", "schema.yaml")
CONTENT_DIR = os.path.join(POC_DIR, "content")


def load_schema(path: str = SCHEMA_PATH) -> dict[str, Any]:
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_content(content_dir: str = CONTENT_DIR) -> dict[str, list[dict]]:
    """Gộp mọi *.yaml trong content/ thành một tập node + edge.

    Cho phép tách seed thành nhiều file sau này (mỗi mảng/cụm một file).
    """
    nodes: list[dict] = []
    edges: list[dict] = []
    for fp in sorted(glob.glob(os.path.join(content_dir, "*.yaml"))):
        with open(fp, encoding="utf-8") as f:
            doc = yaml.safe_load(f) or {}
        for n in doc.get("nodes", []) or []:
            n.setdefault("_file", os.path.basename(fp))
            nodes.append(n)
        for e in doc.get("edges", []) or []:
            e.setdefault("_file", os.path.basename(fp))
            edges.append(e)
    return {"nodes": nodes, "edges": edges}
