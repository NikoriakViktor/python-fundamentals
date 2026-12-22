"""Check the final HTML served to crawlers after post-processing."""
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

from postbuild_links import BOOK, translated_routes


class Head(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.meta = {}
        self.alternate = []
        self.canonical = []
        self.lang = None
        self.title = ""
        self.in_title = False
        self.feed(path.read_text(encoding="utf-8").split("</head>", 1)[0])

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "title":
            self.in_title = True
        if tag == "meta":
            self.meta[a.get("name") or a.get("property")] = a.get("content")
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical.append(a.get("href"))
        if tag == "link" and a.get("rel") == "alternate" and a.get("hreflang"):
            self.alternate.append((a["hreflang"], a.get("href")))

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data


def check(site):
    sitemap = [v.text for v in ET.parse(site / "sitemap.xml").iterfind(".//{*}loc")]
    titles, descriptions = set(), set()
    for slug in translated_routes():
        pair = {"uk": BOOK + slug, "en": BOOK + "en/" + slug}
        for lang, prefix in (("uk", ""), ("en", "en/")):
            url = pair[lang]
            h = Head(site / prefix / slug / "index.html")
            assert h.lang == lang, (url, h.lang)
            assert h.canonical == [url], (url, h.canonical)
            assert sorted(h.alternate) == sorted(pair.items()), (url, h.alternate)
            assert sitemap.count(url) == 1, (url, "sitemap")
            if lang == "en":
                desc = h.meta.get("description")
                assert desc and desc not in descriptions, (url, desc)
                assert h.title and h.title not in titles, (url, h.title)
                assert not re.search("[А-Яа-яІіЇїЄєҐґ]", desc + h.title), (url, desc, h.title)
                assert h.meta.get("og:url") == url, url
                assert h.meta.get("og:locale") == "en_US", url
                for key in ("og:", "twitter:"):
                    assert h.meta.get(key + "description") == desc, (url, key)
                    assert h.meta.get(key + "title") == h.title, (url, key, h.title, h.meta.get(key + "title"))
                titles.add(h.title)
                descriptions.add(desc)
    assert titles, "No English pages found"
    print(f"Verified {len(titles)} English pages and their Ukrainian counterparts")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
