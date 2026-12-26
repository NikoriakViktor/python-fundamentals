"""Check the final HTML served to crawlers after post-processing."""
import re
import json
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

from postbuild_links import BOOK, translated_routes
from service_pages import SHORT_ENGLISH, TWINS, has_language_pair, is_service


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


class Article(HTMLParser):
    def __init__(self, article):
        super().__init__()
        self.refs = set()
        self.headings = 0
        self.feed(article)
        self.close()

    def handle_starttag(self, tag, attrs):
        if tag == "h1":
            self.headings += 1
        key = {"img": "src", "iframe": "src", "a": "href"}.get(tag)
        ref = dict(attrs).get(key)
        if ref:
            self.refs.add(ref)


def check_articles(site, sitemap):
    """Catch publication regressions that are invisible in notebook source."""
    from urllib.parse import urljoin, urlsplit, unquote

    seen = {}
    targets = set()
    fragments = {}
    pairs = set(translated_routes())
    for url in sitemap:
        if not url.startswith(BOOK) or not url.endswith("/"):
            continue
        route = url[len(BOOK):]
        path = site / route / "index.html"
        page = path.read_text(encoding="utf-8")
        article = page.partition("<article")[2].partition("</article>")[0]
        parsed = Article(article)
        assert parsed.headings == 1, (route, "heading")
        title = re.search(r"<title>(.*?)</title>", page, re.S)[1]
        assert title not in seen, (route, seen.get(title), title)
        seen[title] = route
        assert not re.search(r"<strong>(?:init|repr|next|name|call|wrapped|getattr|getattribute)</strong>", article), route
        fragments[route] = set(re.findall(r'\bid="([^"]+)"', page))
        hrefs = {urljoin(url, h) for h in parsed.refs}
        en = route.startswith("en/")
        slug = route.removeprefix("en/")
        if slug in pairs:
            assert BOOK + ("" if en else "en/") + slug in hrefs, (route, "language switch")
        for h in hrefs:
            if h.startswith(BOOK):
                targets.add((route, h))

    for route, dest in targets:
        parts = urlsplit(dest[len(BOOK):])
        target = unquote(parts.path)
        if target in fragments:
            assert not parts.fragment or unquote(parts.fragment) in fragments[target], (route, dest)
        else:
            assert (site / target).is_file(), (route, dest)
    print(f"Checked {len(seen)} articles and {len(targets)} internal link targets")


def check(site):
    sitemap = [v.text for v in ET.parse(site / "sitemap.xml").iterfind(".//{*}loc")]
    check_articles(site, [*sitemap, BOOK + "en/interactive/", *(BOOK + route for route in sorted(SHORT_ENGLISH | TWINS.keys()))])
    assert not [u for u in sitemap if is_service(u.removeprefix(BOOK))], "Service pages in the sitemap"
    titles, descriptions = set(), set()
    diagrams = {p.relative_to(site).as_posix() for p in (site / "interactive").rglob("*.html")
                if p != site / "interactive/index.html"}
    assert diagrams, "Missing interactive pages"
    assert (site / "assets/og-card-en.png").is_file()
    for slug in [*translated_routes(), *sorted(diagrams)]:
        pair = {"uk": BOOK + slug, "en": BOOK + "en/" + slug}
        for lang, prefix in (("uk", ""), ("en", "en/")):
            url = pair[lang]
            path = site / prefix / slug
            if slug not in diagrams:
                path /= "index.html"
            h = Head(path)
            assert h.lang == lang, (url, h.lang)
            assert h.canonical == [url], (url, h.canonical)
            assert sorted(h.alternate) == (sorted(pair.items()) if has_language_pair(slug) else []), (url, h.alternate)
            service = is_service(prefix + slug)
            assert sitemap.count(url) == (0 if service else 1), (url, "sitemap")
            assert h.meta.get("robots") == ("noindex, follow" if service else None), (url, "robots")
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
                image = BOOK + "assets/og-card-en.png"
                assert h.meta.get("og:image") == h.meta.get("twitter:image") == image, url
                assert h.meta.get("twitter:card") == "summary_large_image", url
                scripts = re.findall(r'<script id="book-seo" type="application/ld\+json">(.*?)</script>', path.read_text())
                assert len(scripts) == 1, url
                data = json.loads(scripts[0])
                assert data["url"] == url and data["inLanguage"] == "en", url
                assert data["name"] == (h.title if slug else "Python Fundamentals") and data["description"] == desc, url
                assert data["author"]["@id"] == "https://nikoriak.dev/about/#person", url
                assert (data["isPartOf"] if slug else data)["@id"] == BOOK + "en/#book", url
                titles.add(h.title)
                descriptions.add(desc)
    assert titles, "No English pages found"
    print(f"Verified {len(titles)} English pages and their Ukrainian counterparts")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
