"""Edition-specific navigation and lesson links for the rendered book."""
from pathlib import Path
import re
from urllib.parse import urljoin

CHAPTERS = (
    ("Diagrams", "interactive/"),
    ("Start", "01_start/"), ("Basics", "02_basics/01_variables_and_types/"),
    ("Functions", "03_functions/01_functions/"), ("Programs", "04_program/01_modules_stdlib/"),
    ("Functional", "03_functions/04_function_objects/"), ("Reliability", "04_program/07_context_managers/"),
    ("OOP", "05_oop/01_classes/"), ("Algorithms", "06_algorithms/01_big_o/"),
    ("Concurrency", "07_concurrency/01_concurrency_intro/"),
)
# The chapters of these folders that belong to the earlier of their two parts, as in STORY of gen_mkdocs.py.
EARLY_PART = {
    "03_functions": {"01_functions", "02_functions_abstraction", "02a_args_kwargs", "02a_unpacking", "02a_parameter_kinds", "02a_call_errors", "02a_mutable_default", "02b_four_patterns", "03_namespaces_legb"},
    "04_program": {"01_modules_stdlib", "01a_command_line", "02_modules_summary", "03_exceptions", "04_exceptions_summary",
                   "05_files_json", "06_files_json_summary"},
}
# One entry per numbered lesson. The values are workbook numbers, not nav positions.
WORKBOOKS = {
    "03_functions": [1, 1, 2, 3, 4, 4, 5, 6, 5, 7, 3, 3, 3, 3],
    "04_program": [1, 1, 2, 2, 3, 3, 4, 5, 6, 7],
    "05_oop": [1, 2, 3, 3, 4, 4, 5, 6, 7],
    "06_algorithms": [1, 1, 2, 3, 4, 4, 5, 2, 3, 6, 6, 7, 7, 8, 8, 9, 5],
    "07_concurrency": [1, 2, 3, 4, 4, 5],
}
DIAGRAMS = {
    "04_bool_and_conditions": "conditions_and_loops",
    "05_decorators": "flow_03_decorator_call",
    "07_iterators_generators": "flow_03_generator_pipeline",
    "07_context_managers": "flow_04_program_with",
    "05_encapsulation": "flow_05_oop_order_lifecycle",
    "pattern_03_composition": "pattern_03_composition",
    "03_search_dispatcher": "flow_06_dispatch_lookup",
    "07_stack_queue_deque": "flow_06_dispatcher_queue",
    "01_concurrency_intro": "flow_07_wait_or_compute",
    "01b_gil_processes": "flow_07_wait_or_compute",
    "01c_asyncio_first_steps": "flow_07_event_loop",
    "06_asyncio": "flow_07_event_loop",
}
UI = {
    "Основи Python — Viktor Nikoriak": "Python Fundamentals — Viktor Nikoriak",
    "Перейти до вихідного коду": "Go to source", "Перейти до змісту": "Skip to content",
    "Редагувати сторінку": "Edit this page", "Повернутись нагору": "Back to top",
    "Темна тема": "Dark theme", "Світла тема": "Light theme",
    "Вкладки": "Tabs", "Навігація": "Navigation", "Зміст": "Contents",
    "Хедер": "Header", "Футер": "Footer", "Шукати": "Search", "Про книгу": "Book home",
    "Назад": "Previous", "Вперед": "Next", "текст —": "text —", "код —": "code —",
    "Скопійовано в буфер": "Copied to clipboard", "Скопіювати в буфер": "Copy to clipboard",
    "Ще 1 збіг на цій сторінці": "1 more on this page",
    "Ще # збігів на цій сторінці": "# more on this page",
    "Збігів не знайдено": "No matching documents", "Знайдено 1 збіг": "1 matching document",
    "Знайдено # збігів": "# matching documents", "Розпочніть писати для пошуку": "Type to start searching",
    "Не знайдено запиту": "Missing", "Обрати версію": "Select version",
}

def english_navigation(body, book, route):
    def translate(s):
        for old, new in UI.items():
            s = s.replace(old, new)
        return s

    # Only replace chrome, preserving Ukrainian examples, links and code in the article.
    before, tag, rest = body.partition("<article")
    if not tag:
        return body
    content, end, after = rest.partition("</article>")
    tabs = []
    for name, path in (("Home", ""), *CHAPTERS):
        chapter = path.split("/")[0]
        active = route.split("/")[0] == chapter
        if active and chapter in EARLY_PART:   # one folder, two parts of the book
            here = route.split("/")[1] if "/" in route else ""
            active = (here not in EARLY_PART[chapter]) == (name in ("Functional", "Reliability"))
        cls = "md-tabs__item" + (" md-tabs__item--active" if active else "")
        tabs.append(f'<li class="{cls}"><a class="md-tabs__link" href="{book}en/{path}">{name}</a></li>')
    before = re.sub(r'(<ul class="md-tabs__list"[^>]*>).*?</ul>',
                    lambda m: m[1] + "".join(tabs) + "</ul>", before, count=1, flags=re.S)
    # The English edition is the last top-level section of the generated sidebar.
    start = before.find('class="md-nav md-nav--primary')
    if start >= 0:
        menu = before.find('<ul class="md-nav__list"', start)
        active = before.find('<li class="md-nav__item md-nav__item--active', menu)
        if 0 <= menu < active and 'data-md-level="1"' in before[active:]:
            before = before[:before.index(">", menu)+1] + before[active:]
    if not route:
        after = re.sub(r'<a [^>]*class="md-footer__link md-footer__link--prev".*?</a>', '', after, count=1, flags=re.S)
    content = content.replace("Редагувати сторінку", "Edit this page")
    return translate(before) + tag + content + end + translate(after)

def enrich(body, book, route, lang):
    en = lang == "en"
    prefix = "en/" if en else ""
    if en:
        body = english_navigation(body, book, route)
    article = body.partition("<article")[2].partition("</article>")[0]
    here = book + prefix + route
    links = {urljoin(here, link) for link in re.findall(r'href="([^"]*)"', article)}
    other = book + ("" if en else "en/") + route
    if other not in links and 'id="edition-link"' not in body:
        label, target = ("Українська", "uk") if en else ("Read in English", "en")
        switch = f'<p id="edition-link"><a href="{other}" lang="{target}">{label}</a></p>'
        body = re.sub(r'(<article\b[^>]*>)', lambda m: m[1]+switch, body, count=1)

    chapter, _, name = route.rstrip("/").partition("/")
    actions = []
    if chapter in WORKBOOKS and re.match(r"^\d\d_", name):
        number = WORKBOOKS[chapter][int(name[:2])-1]
        directory = Path("docs") / prefix / "practice" / chapter
        workbook, = directory.glob(f"{number:02}_*.ipynb")
        url = f"{book}{prefix}practice/{chapter}/{workbook.stem}/"
        if url not in links:
            label = "Try the exercises" if en else "Перейти до вправ"
            actions.append(f'<a href="{url}">{label}</a>')
    if en and name.split("/")[-1] in DIAGRAMS:
        diagram = DIAGRAMS[name.split("/")[-1]]
        url = f"{book}en/interactive/{diagram}.html"
        if url not in links:
            actions.append(f'<a href="{url}">Open diagram</a>')
    if actions and 'id="lesson-actions"' not in article:
        box = '<p id="lesson-actions">' + ' · '.join(actions) + '</p>'
        pos = body.find('<aside class="nk-help"')
        if pos < 0:
            pos = body.index("</article>")
        body = body[:pos] + box + body[pos:]
    return body

def normalize_headings(site):
    """Preserve heading IDs and fragments when demoting secondary notebook titles."""
    for path in site.rglob("index.html"):
        page = path.read_text(encoding="utf-8")
        head, sep, rest = page.partition("<article")
        article, end, tail = rest.partition("</article>")
        if article.count("<h1") < 2:
            continue
        first = article.index("</h1>") + 5
        article = article[:first] + re.sub(r"<(/?)h1\b", r"<\1h2", article[first:])
        path.write_text(head + sep + article + end + tail, encoding="utf-8")

