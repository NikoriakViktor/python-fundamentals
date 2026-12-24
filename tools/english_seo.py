"""Finalize both language links and English metadata after descriptions settle."""
from html import escape
import gzip
import json
import re
import xml.etree.ElementTree as ET

from check_english_seo import Head
from postbuild_links import BOOK, translated_routes

IMAGE = BOOK + "assets/og-card-en.png"
# The @id of the book, of its Ukrainian original and of the author are those of nikoriak.dev (tools/brand-graph.json in
# NikoriakViktor.github.io) and geohydroai.org: change them together.
TITLE = "Python Fundamentals"
BOOK_ID = BOOK + "en/#book"
ORIGINAL_ID = BOOK + "#book"
AUTHOR = {"@type": "Person", "@id": "https://nikoriak.dev/about/#person", "name": "Viktor Nikoriak",
          "alternateName": "Віктор Нікоряк", "url": "https://nikoriak.dev/about/"}
NS = "http://www.sitemaps.org/schemas/sitemap/0.9"


def add_diagrams(site, routes):
    sitemap = site / "sitemap.xml"
    tree = ET.parse(sitemap)
    root = tree.getroot()
    ET.register_namespace("", NS)
    known = {el.text for el in root.iterfind(".//{*}loc")}
    for route in routes:
        pair = {"uk": BOOK + route, "en": BOOK + "en/" + route}
        links = "".join(f'<link rel="alternate" hreflang="{lang}" href="{url}">\n'
                        for lang, url in pair.items())
        for lang, url in pair.items():
            if url not in known:
                entry = ET.SubElement(root, f"{{{NS}}}url")
                ET.SubElement(entry, f"{{{NS}}}loc").text = url
                known.add(url)
            path = site / url.removeprefix(BOOK)
            head, body = path.read_text().split("</head>", 1)
            head = re.sub(r'<link rel="(?:alternate|canonical)"[^>]*>\s*', "", head)
            if lang == "uk":
                head = head.replace("<html>", '<html lang="uk">', 1)
            path.write_text(head + f'<link rel="canonical" href="{url}">\n' + links + "</head>" + body)
    ET.indent(tree)
    tree.write(sitemap, encoding="utf-8", xml_declaration=True)
    zipped = site / "sitemap.xml.gz"
    if zipped.exists():
        zipped.write_bytes(gzip.compress(sitemap.read_bytes(), mtime=0))


def finalize(site):
    diagrams = sorted(p.relative_to(site / "en").as_posix()
                      for p in (site / "en/interactive").rglob("*.html")
                      if p != site / "en/interactive/index.html")
    add_diagrams(site, diagrams)
    for route in [*translated_routes(), *diagrams]:
        url = BOOK + "en/" + route
        path = site / "en" / route
        if path.is_dir():
            path /= "index.html"
        parsed = Head(path)
        title = parsed.title
        description = parsed.meta["description"]
        head, body = path.read_text().split("</head>", 1)
        head = head.replace(BOOK + "assets/og-card.png", IMAGE)
        if route in diagrams:
            tags = {
                "og:type": "article", "og:locale": "en_US", "og:url": url,
                "og:site_name": "Python Fundamentals — Viktor Nikoriak",
                "og:title": title, "og:description": description, "og:image": IMAGE,
                "og:image:width": "1200", "og:image:height": "630",
                "og:image:alt": "Python Fundamentals by Viktor Nikoriak",
                "twitter:card": "summary_large_image", "twitter:title": title,
                "twitter:description": description, "twitter:image": IMAGE,
            }
            for key, value in tags.items():
                attr = "property" if key.startswith("og:") else "name"
                head = re.sub(f'<meta {attr}="{key}"[^>]*>\\s*', "", head)
                head += f'<meta {attr}="{key}" content="{escape(value)}">\n'

        data = {
            "@context": "https://schema.org", "@type": "Book" if not route else "LearningResource",
            "name": title if route else TITLE, "description": description, "inLanguage": "en",
            "url": url, "image": IMAGE, "isAccessibleForFree": True,
            "author": AUTHOR,
        }
        if route:
            data["isPartOf"] = {"@type": "Book", "@id": BOOK_ID, "name": TITLE, "url": BOOK + "en/"}
            data["learningResourceType"] = "Interactive example" if route in diagrams else "Study material"
        else:
            data |= {"@id": BOOK_ID, "translationOfWork": {"@id": ORIGINAL_ID}, "bookFormat": "https://schema.org/EBook",
                     "license": "https://creativecommons.org/licenses/by/4.0/"}
        payload = json.dumps(data, ensure_ascii=False).replace("<", r"\u003c")
        head = re.sub(r'<script id="book-seo".*?</script>\s*', "", head, flags=re.S)
        head += f'<script id="book-seo" type="application/ld+json">{payload}</script>\n'
        path.write_text(head + "</head>" + body)
