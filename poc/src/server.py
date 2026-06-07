"""Bridge nhẹ: phục vụ bản đồ M3 (web/) + API gọi agent live.

Một server stdlib (không thêm dependency). Mở http://localhost:8000 để map gọi
M4/M5/M9 *trực tiếp* khi tap node — thay cho summary baked. Cùng origin nên không vướng CORS.
- Không có ANTHROPIC_API_KEY -> agent chạy StubLLM (offline) như thường.
- Có key            -> M4 (sonnet) / M5,M9 (haiku) tự bật, ĐỔI 0 DÒNG.

Endpoint:
  GET /api/scholar?q=<câu hỏi>&depth=basic|deep
  GET /api/npc?node=<id>&persona=co_thu_sinh|ong_lao_cau_ca|ba_ban_hang
  GET /api/guard?node=<id>

Chạy: python server.py   (Ctrl+C để dừng)
"""
from __future__ import annotations

import http.server
import json
import os
import sys
import urllib.parse

from common import POC_DIR, force_utf8_stdout
from kg import build_graph
from rag import Retriever
from scholar import Scholar
from narrator import Narrator
from guard import Guard

WEB_DIR = os.path.join(POC_DIR, "web")
PORT = 8000

# Dựng 1 lần, chia sẻ cho mọi request (KG + retriever dùng chung)
_G = build_graph()
_R = Retriever()
SCHOLAR = Scholar(retriever=_R)
NARRATOR = Narrator(g=_G, retriever=_R)
GUARD = Guard(_G)


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=WEB_DIR, **k)

    def _json(self, obj, code=200):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        if not u.path.startswith("/api/"):
            return super().do_GET()
        q = urllib.parse.parse_qs(u.query)
        one = lambda k, d="": q.get(k, [d])[0]
        try:
            if u.path == "/api/scholar":
                self._json({"text": SCHOLAR.answer(one("q"), depth=one("depth", "basic"))})
            elif u.path == "/api/npc":
                self._json({"text": NARRATOR.introduce(one("node"), one("persona", "co_thu_sinh"))})
            elif u.path == "/api/guard":
                v = GUARD.check_node(one("node"))
                self._json({"ok": v.ok, "warn": v.warn, "label": v.label(), "reason": v.reason})
            else:
                self._json({"error": "unknown endpoint"}, 404)
        except Exception as e:
            self._json({"error": str(e)}, 500)

    def log_message(self, *a):  # tắt log ồn
        pass


def main() -> int:
    force_utf8_stdout()
    os.chdir(WEB_DIR)
    key = "có" if os.environ.get("ANTHROPIC_API_KEY") else "CHƯA (StubLLM offline)"
    print(f"Bridge M3↔agent đang chạy: http://localhost:{PORT}")
    print(f"  API key: {key}  ·  web: {WEB_DIR}")
    print("  Mở link trên trình duyệt; tap node để gọi M4/M5/M9 live. Ctrl+C để dừng.")
    with http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nĐã dừng.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
