"""Pages for readers only: open from the chapters, but not offered to search engines.

The interactive section holds diagrams that belong to the chapters. Such a page gets
<meta name="robots" content="noindex, follow"> and leaves the sitemap. It must stay crawlable
(no robots.txt rule): Google has to read the page to see the noindex.
READING lists the pages of the section that are reading material in their own right. The English
ones are still much shorter: add them here once they are written in full.
"""
import gzip
import re
import xml.etree.ElementTree as ET
from html import escape

from page_descriptions import shorten, text_of

NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
SERVICE = re.compile(r"(?:en/)?interactive/")
READING = re.compile(r"interactive/(?:(?:index\.html)?$|classes/|algorithms_live\.html$|classes_object_map\.html$)")
ROBOTS = '<meta name="robots" content="noindex, follow">'
ANY_ROBOTS = re.compile(r'<meta\b[^>]*\bname="robots"[^>]*>\s*', re.I)
HREFLANG = re.compile(r'<link\b(?=[^>]*\brel="?alternate)(?=[^>]*\bhreflang=)[^>]*>\s*', re.I)


def is_service(route):
    """`route` is the page's path from the root of the book: interactive/x.html, en/interactive/."""
    return bool(SERVICE.match(route)) and not READING.match(route)


def has_language_pair(route):
    """hreflang joins two pages that are both offered to search engines."""
    slug = route.removeprefix("en/")
    return not is_service(slug) and not is_service("en/" + slug)


def describe(head, body):
    """These pages are written by hand, without a description: take their lead or first paragraph."""
    if re.search(r'<meta\b[^>]*\bname="description"', head):
        return head
    for text in re.findall(r'<(?:p|div)\b[^>]*class="[^"]*\blead\b[^"]*"[^>]*>(.*?)</(?:p|div)>', body, re.S) + \
            re.findall(r"<p\b[^>]*>(.*?)</p>", body, re.S):
        if len(text_of(text)) >= 40:
            return head + f'<meta name="description" content="{escape(shorten(text_of(text)))}">\n'
    return head


def withhold(site, book):
    """Mark service pages noindex, drop them from the sitemap and list the reading pages of the section there."""
    marked, reading = 0, []
    for path in sorted(site.rglob("*.html")):
        route = path.relative_to(site).as_posix()
        if not SERVICE.match(route):
            continue
        head, end, body = path.read_text(encoding="utf-8").partition("</head>")
        if not end:
            raise ValueError(f"service_pages: no </head> in {path}")
        head = ANY_ROBOTS.sub("", head)
        if is_service(route):
            head += ROBOTS + "\n"
            marked += 1
        else:
            head = describe(head, body)
            reading.append(book + ("interactive/" if route == "interactive/index.html" else route))  # its canonical
        if not has_language_pair(route):
            head = HREFLANG.sub("", head)
        path.write_text(head + end + body, encoding="utf-8")

    sitemap = site / "sitemap.xml"
    ET.register_namespace("", NS)
    tree = ET.parse(sitemap)
    root = tree.getroot()
    dropped = [entry for entry in root
               if is_service(entry.findtext(f"{{{NS}}}loc", "").strip().removeprefix(book))]
    for entry in dropped:
        root.remove(entry)
    known = {entry.findtext(f"{{{NS}}}loc", "").strip() for entry in root}
    added = [url for url in reading if url not in known]
    for url in added:
        ET.SubElement(ET.SubElement(root, f"{{{NS}}}url"), f"{{{NS}}}loc").text = url
    if dropped or added:
        ET.indent(tree)
        tree.write(sitemap, encoding="utf-8", xml_declaration=True)
        zipped = site / "sitemap.xml.gz"
        if zipped.exists():
            zipped.write_bytes(gzip.compress(sitemap.read_bytes(), mtime=0))
    print(f"service_pages: {marked} pages noindex, {len(dropped)} removed from the sitemap, "
          f"{len(added)} added, {len(root)} in total")
    return marked, len(dropped), len(added)
