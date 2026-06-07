"""Test/CI cho POC — chạy được offline, không cần API key.

Chạy: python poc/tests/test_poc.py     (exit != 0 nếu fail -> dùng cho CI)
Phủ: validate (pass + bắt lỗi), M1 (aha neighbor + path), M2 (retrieval + né out-of-KG),
     M9 (catch-rate ≥ 90%), M5 (hook + né out-of-KG).
"""
import os
import sys
import unittest

SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src")
sys.path.insert(0, SRC)

from common import force_utf8_stdout, load_content, load_schema  # noqa: E402
from validate import validate  # noqa: E402
from kg import build_graph, neighborhood, find_path  # noqa: E402
from rag import Retriever  # noqa: E402
from guard import Guard, TEST_SET  # noqa: E402
from narrator import Narrator  # noqa: E402

force_utf8_stdout()


class TestContent(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = load_schema()
        cls.content = load_content()
        cls.g = build_graph(cls.content)

    def test_validate_passes(self):
        r = validate(self.content, self.schema)
        self.assertTrue(r.ok(), f"validate có lỗi: {r.errors}")

    def test_validate_catches_bad_endpoint(self):
        bad = {
            "nodes": [
                {"id": "a", "type": "Verse", "attrs": {"text": "x", "line_number": 1}, "citation": "c", "verified": False},
                {"id": "b", "type": "Author", "attrs": {"name": "y"}, "citation": "c", "verified": False},
            ],
            "edges": [{"source": "a", "type": "DERIVED_FROM", "target": "b", "citation": "c", "verified": False}],
        }
        self.assertFalse(validate(bad, self.schema).ok())  # Verse->Author sai cho DERIVED_FROM

    def test_kg_aha_neighbor(self):
        nbrs = [nb for _, _, nb in neighborhood(self.g, "to_nga")]
        self.assertIn("ho_xuan_huong", nbrs)

    def test_kg_aha_path(self):
        p = find_path(self.g, "verse_0015", "ho_xuan_huong")
        self.assertIsNotNone(p)
        self.assertIn("to_nga", p)


class TestRag(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = Retriever()

    def test_search_relevant(self):
        self.assertTrue(any(h["id"] == "to_nga" for h in self.r.search("tố nga", k=3)))

    def test_search_out_of_kg(self):
        hits = self.r.search("phở", k=3)
        self.assertTrue(not hits or hits[0]["score"] < 0.35)


class TestGuard(unittest.TestCase):
    def test_catch_rate(self):
        guard = Guard()
        bad = caught = 0
        for claim, expected_true in TEST_SET:
            if not expected_true:
                bad += 1
                caught += int(not guard.check_claim(claim).ok)
        self.assertGreaterEqual(caught / bad, 0.9)


class TestNarrator(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.n = Narrator()

    def test_intro_hook(self):
        self.assertIn("Hồ Xuân Hương", self.n.introduce("to_nga", "co_thu_sinh"))

    def test_out_of_kg(self):
        self.assertIn("chưa tỏ tường", self.n.respond("phở", "ba_ban_hang"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
