"""Pages for readers only: open from the chapters, but not offered to search engines.

The interactive section holds diagrams that belong to the chapters. Such a page gets
<meta name="robots" content="noindex, follow"> and leaves the sitemap. It must stay crawlable
(no robots.txt rule): Google has to read the page to see the noindex.
READING lists the pages of the section that are reading material in their own right. The English
ones are still much shorter: add them here once they are written in full.
SHORT_ENGLISH lists the English labs, projects, summaries and schemes that only outline the Ukrainian page
(a hundred or two words against thousands). The Ukrainian pages stay in search. Delete a line here
once its English page is written in full.
TWINS lists the notebooks of the reference that repeat a page of reference/python_core/ so that a reader can run
the code in Colab. Both stay on the site; the notebook names the reference page as canonical and leaves the sitemap.
"""
import gzip
import re
import xml.etree.ElementTree as ET
from html import escape

from page_descriptions import shorten, text_of

NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
SERVICE = re.compile(r"(?:en/)?interactive/")
READING = re.compile(r"interactive/(?:(?:index\.html)?$|classes/|algorithms_live\.html$|classes_object_map\.html$)")
SHORT_ENGLISH = {
    "en/02_basics/10b_data_formats/",
    "en/02_basics/11_loops_dicts_comprehensions_summary/",
    "en/02_basics/projects/cafe_shift_quest/",
    "en/02_basics/projects/parcel_puzzle/",
    "en/02_basics/projects/restaurant_tips/",
    "en/03_functions/06_decorators_architecture/",
    "en/03_functions/09_iterators_advanced/",
    "en/04_program/02_modules_summary/",
    "en/04_program/04_exceptions_summary/",
    "en/04_program/06_files_json_summary/",
    "en/04_program/context_manager_scheme/",
    "en/05_oop/02_classes_titanic_lab/",
    "en/05_oop/04_inheritance_titanic_lab/",
    "en/05_oop/04a_titanic_rescue/",
    "en/05_oop/06_cars_lab/",
    "en/05_oop/08_descriptors_lab/",
    "en/05_oop/09_analytics_engine_project/",
    "en/06_algorithms/02_big_o_taxi_lab/",
    "en/06_algorithms/03_search_dispatcher/",
    "en/06_algorithms/04_hashing_dispatcher/",
    "en/06_algorithms/05_list_data_structure/",
    "en/06_algorithms/06_list_data_structure_lab/",
    "en/06_algorithms/09_search_hashing_lab/",
    "en/06_algorithms/11_sorting_lab/",
    "en/06_algorithms/13_trees_lab/",
    "en/06_algorithms/15_graphs_lab/",
    "en/06_algorithms/diagrams/graphs/",
    "en/06_algorithms/diagrams/greedy_dp/",
    "en/06_algorithms/diagrams/list_data_structure/",
    "en/06_algorithms/diagrams/search_hashing/",
    "en/06_algorithms/diagrams/sorting/",
    "en/06_algorithms/diagrams/stack_queue_deque/",
    "en/06_algorithms/diagrams/trees/",
    "en/06_algorithms/neo4j/",
    "en/07_concurrency/03_multithreaded_scraper/",
}
TWINS = {f"reference/{name}/": f"reference/python_core/{name}/" for name in (
    "dicts", "exceptions", "file_io_json", "functions", "lists", "sets", "strings", "tuples")}
TWINS["reference/python_helper_toolkit/"] = "reference/python_core/introspection_debug_tools/"
CANONICAL = re.compile(r'(<link rel="canonical" href=")[^"]*(")')
ROBOTS = '<meta name="robots" content="noindex, follow">'
ANY_ROBOTS = re.compile(r'<meta\b[^>]*\bname="robots"[^>]*>\s*', re.I)
HREFLANG = re.compile(r'<link\b(?=[^>]*\brel="?alternate)(?=[^>]*\bhreflang=)[^>]*>\s*', re.I)


def is_service(route):
    """`route` is the page's path from the root of the book: interactive/x.html, en/interactive/."""
    if route.removesuffix("index.html") in SHORT_ENGLISH:
        return True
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


def point_twins(site, book):
    """Give every notebook of TWINS the canonical address of its reference page."""
    for route, main in TWINS.items():
        path = site / route / "index.html"
        if not path.is_file():
            continue
        if not (site / main / "index.html").is_file():
            raise ValueError(f"service_pages: {route} points at a missing page {main}")
        head, end, body = path.read_text(encoding="utf-8").partition("</head>")
        head, found = CANONICAL.subn(lambda m: m[1] + book + main + m[2], head)
        if found != 1:
            raise ValueError(f"service_pages: {found} canonical links in {path}")
        path.write_text(head + end + body, encoding="utf-8")


def withhold(site, book):
    """Mark service pages noindex, drop them from the sitemap and list the reading pages of the section there."""
    point_twins(site, book)
    marked, reading = 0, []
    for path in sorted(site.rglob("*.html")):
        route = path.relative_to(site).as_posix()
        # Of the ordinary chapters only the short English pages and their Ukrainian pairs (hreflang) change.
        if not SERVICE.match(route) and has_language_pair(route.removesuffix("index.html")):
            continue
        head, end, body = path.read_text(encoding="utf-8").partition("</head>")
        if not end:
            raise ValueError(f"service_pages: no </head> in {path}")
        head = ANY_ROBOTS.sub("", head)
        if is_service(route):
            head += ROBOTS + "\n"
            marked += 1
        elif SERVICE.match(route):
            head = describe(head, body)
            reading.append(book + ("interactive/" if route == "interactive/index.html" else route))  # its canonical
        if not has_language_pair(route):
            head = HREFLANG.sub("", head)
        path.write_text(head + end + body, encoding="utf-8")

    sitemap = site / "sitemap.xml"
    ET.register_namespace("", NS)
    tree = ET.parse(sitemap)
    root = tree.getroot()
    routes = {entry: entry.findtext(f"{{{NS}}}loc", "").strip().removeprefix(book) for entry in root}
    dropped = [entry for entry, route in routes.items() if is_service(route) or route in TWINS]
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
