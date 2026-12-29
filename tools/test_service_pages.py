"""python -m unittest discover -s tools -p test_service_pages.py"""
import gzip
import tempfile
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET
from pathlib import Path

from service_pages import NS, ROBOTS, SHORT_ENGLISH, is_service, withhold

BOOK = "https://nikoriak.dev/python-fundamentals/"
SERVICE = ["interactive/a.html", "en/interactive/", "en/interactive/a.html", "en/interactive/classes/list.html"]
READING = ["interactive/", "interactive/classes/list.html", "interactive/algorithms_live.html", "interactive/classes/index.html"]
PAIR = '<link rel="alternate" hreflang="en" href="x">'
CHAPTERS = ["", "en/", "05_oop/01_classes/", "en/practice/interactive/"]


class ServicePagesTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.site = Path(tmp.name)
        rows = ""
        for route in SERVICE + READING + CHAPTERS:
            path = self.file(route)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("<html><head><title>x</title>" + PAIR + "</head><body>text</body></html>", encoding="utf-8")
            if route not in READING[1:]:  # builders list only their own pages, not the ready-made HTML
                rows += f"<url><loc>{BOOK}{route}</loc><lastmod>2026-12-01</lastmod></url>"
        (self.site / "sitemap.xml").write_text(f'<urlset xmlns="{NS}">{rows}</urlset>', encoding="utf-8")
        (self.site / "sitemap.xml.gz").write_bytes(b"old")

    def file(self, route):
        return self.site / route / "index.html" if not route or route.endswith("/") else self.site / route

    def test_only_service_pages_are_withheld(self):
        before = {r: self.file(r).read_bytes() for r in CHAPTERS}
        self.assertEqual(withhold(self.site, BOOK), (4, 4, 3))
        for route in SERVICE:
            self.assertEqual(self.file(route).read_text().split("</head>")[0].count(ROBOTS), 1)
        for route in READING:
            self.assertNotIn("robots", self.file(route).read_text())
        for route in SERVICE + READING:  # no page of the section has an indexable pair yet
            self.assertNotIn("hreflang", self.file(route).read_text())
        self.assertEqual(before, {r: self.file(r).read_bytes() for r in CHAPTERS})
        entries = ET.parse(self.site / "sitemap.xml").getroot()
        self.assertEqual([e.findtext(f"{{{NS}}}loc") for e in entries], [BOOK + r for r in READING[:1] + CHAPTERS + sorted(READING[1:])])
        self.assertEqual({e.findtext(f"{{{NS}}}lastmod") for e in entries}, {"2026-12-01", None})
        self.assertEqual(gzip.decompress((self.site / "sitemap.xml.gz").read_bytes()),
                         (self.site / "sitemap.xml").read_bytes())

    def test_second_run_changes_nothing(self):
        withhold(self.site, BOOK)
        first = {p: p.read_bytes() for p in self.site.rglob("*") if p.is_file()}
        self.assertEqual(withhold(self.site, BOOK), (4, 0, 0))
        self.assertEqual(first, {p: p.read_bytes() for p in first})

    def test_twin_notebook_names_the_reference_page_as_canonical(self):
        notebook, main = "reference/lists/", "reference/python_core/lists/"
        for route in (notebook, main):
            path = self.file(route)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(f'<html><head><link rel="canonical" href="{BOOK}{route}"></head><body>text</body></html>', encoding="utf-8")
        sitemap = self.site / "sitemap.xml"
        rows = "".join(f"<url><loc>{BOOK}{route}</loc></url>" for route in (notebook, main))
        sitemap.write_text(sitemap.read_text().replace("</urlset>", rows + "</urlset>"))
        withhold(self.site, BOOK)
        for route in (notebook, main):
            self.assertIn(f'<link rel="canonical" href="{BOOK}{main}">', self.file(route).read_text())
            self.assertNotIn("robots", self.file(route).read_text())
        self.assertNotIn(BOOK + notebook, sitemap.read_text())
        self.assertIn(BOOK + main, sitemap.read_text())

    def add_pair(self, slug):
        for route in (slug, "en/" + slug):
            path = self.file(route)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("<html><head>" + PAIR + "</head><body>text</body></html>", encoding="utf-8")
        sitemap = self.site / "sitemap.xml"
        rows = "".join(f"<url><loc>{BOOK}{route}</loc></url>" for route in (slug, "en/" + slug))
        sitemap.write_text(sitemap.read_text().replace("</urlset>", rows + "</urlset>"))
        return sitemap

    @patch("service_pages.SHORT_ENGLISH", {"en/sample/short/"})
    def test_short_english_page_is_withheld_and_its_pair_stays(self):
        slug = "sample/short/"
        sitemap = self.add_pair(slug)
        withhold(self.site, BOOK)
        self.assertIn(ROBOTS, self.file("en/" + slug).read_text())
        self.assertNotIn("robots", self.file(slug).read_text())
        for route in (slug, "en/" + slug):
            self.assertNotIn("hreflang", self.file(route).read_text())
        self.assertIn(BOOK + slug, sitemap.read_text())
        self.assertNotIn(BOOK + "en/" + slug, sitemap.read_text())

    def test_full_sorting_lab_keeps_both_languages_in_search(self):
        slug = "06_algorithms/11_sorting_lab/"
        sitemap = self.add_pair(slug)
        withhold(self.site, BOOK)
        for route in (slug, "en/" + slug):
            head = self.file(route).read_text().split("</head>")[0]
            self.assertNotIn("noindex", head)
            self.assertIn(PAIR, head)
            self.assertIn(f"<loc>{BOOK}{route}</loc>", sitemap.read_text())

    def test_every_short_english_page_exists(self):
        docs = Path(__file__).resolve().parent.parent / "docs"
        for route in SHORT_ENGLISH:
            page = docs / route.rstrip("/")
            self.assertTrue(any(page.with_suffix(x).is_file() for x in (".md", ".ipynb")), route)

    def test_similar_paths_are_chapters(self):
        self.assertFalse(is_service("practice/interactive/"))
        self.assertFalse(is_service("interactive_mode/"))


if __name__ == "__main__":
    unittest.main()
