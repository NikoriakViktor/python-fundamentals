"""Regression checks for the OOP mental-model chapters (source and built browser)."""
from __future__ import annotations

import argparse
import ast
import functools
import re
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory

FOLDER = "05_oop/patterns"
FIRST = "classes_mental_model"
CHAPTERS = (FIRST, "classes_model_functions", "classes_model_type", "classes_model_lifecycle",
            "classes_map_data", "classes_map_behavior", "classes_map_errors")
FENCE = re.compile(r"^\x60\x60\x60([^\n]*)\n(.*?)^\x60\x60\x60[ \t]*$", re.M | re.S)


def check_source(path: Path) -> int:
    text = path.read_text(encoding="utf-8")
    blocks = list(FENCE.finditer(text))
    assert len(re.findall(r"^\x60\x60\x60", text, re.M)) == len(blocks) * 2, "unbalanced fences"
    diagrams = [m for m in blocks if m.group(1) == "mermaid"]
    assert diagrams, f"{path}: the chapter should keep its visual teaching examples"
    for m in blocks:
        lang, body = m.groups()
        line = text[:m.start()].count("\n") + 1
        assert lang, f"unlabelled fence at line {line}"
        assert not re.search(r"[┌┐└┘│─]", body), f"ASCII diagram at line {line}"
        if lang == "python":
            ast.parse(body, filename=f"{path}:{line}")
    prose = FENCE.sub("", text)
    assert not re.search(r"(?m)^(?![-*] |\d+\. )\S.*\n[-*] ", prose), "check blank lines before Markdown lists"
    print(f"{path}: {len(diagrams)} Mermaid diagrams, {sum(m.group(1) == 'python' for m in blocks)} Python examples")
    if path.stem == FIRST:
        run_examples(path, blocks)
    return len(diagrams)


def run_examples(path: Path, blocks: list) -> None:
    english = "en" in path.parts
    legb = next(m.group(2) for m in blocks if "def show_global(self):" in m.group(2))
    from contextlib import redirect_stdout
    from io import StringIO
    output = StringIO()
    with redirect_stdout(output):
        exec(compile(legb, str(path), "exec"), {})
    assert output.getvalue().splitlines() == (
        ["local", "class level", "global"] if english else ["локальна", "класова", "глобальна"])
    types = next(m.group(2) for m in blocks if "class Fish(Animal):" in m.group(2))
    ns: dict = {}
    exec(compile(types, str(path), "exec"), ns)
    assert isinstance(ns["duck"], ns["Animal"])
    assert not issubclass(ns["Bird"], ns["Fish"])


def check_browser(site: Path, expected: dict[str, int]) -> None:
    # Serve with the same project-path prefix as GitHub Pages.
    with TemporaryDirectory() as root:
        (Path(root) / "python-fundamentals").symlink_to(site.resolve(), target_is_directory=True)
        handler = functools.partial(SimpleHTTPRequestHandler, directory=root)
        render_on_server(handler, expected)


def render_on_server(handler, expected: dict[str, int]) -> None:
    from playwright.sync_api import sync_playwright

    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch()
                for name, viewport, color in [
                    ("desktop dark", {"width": 1440, "height": 900}, "dark"),
                    ("mobile light", {"width": 390, "height": 844}, "light"),
                ]:
                    page = browser.new_page(viewport=viewport, color_scheme=color)
                    # Zensical mounts Mermaid in closed shadow roots. Open them in
                    # this test only, so a rendered error SVG cannot count as success.
                    page.add_init_script("""
                        const attach = Element.prototype.attachShadow;
                        Element.prototype.attachShadow = function(options) {
                            return attach.call(this, {...options, mode: "open"});
                        };
                    """)
                    for chapter, count in expected.items():
                        check_page(page, f"http://127.0.0.1:{server.server_port}/python-fundamentals/{chapter}/", f"{name}, {chapter}", count)
                    page.close()
                browser.close()
        finally:
            server.shutdown()
            thread.join()


def check_page(page, url: str, name: str, expected: int) -> None:
    response = page.goto(url)
    assert response and response.ok, f"{name}: chapter not served"
    page.wait_for_function("""
        n => {
            const diagrams = [...document.querySelectorAll(".md-content .mermaid")];
            return diagrams.length === n && diagrams.every(
                el => (el.shadowRoot || el).querySelector("svg")
            );
        }
    """, arg=expected, timeout=60000)
    failures = page.evaluate("""
        () => [...document.querySelectorAll(".md-content .mermaid")].flatMap((el, i) => {
            const root = el.shadowRoot || el;
            const svg = root.querySelector("svg");
            const box = svg.getBoundingClientRect();
            const error = root.querySelector(".error-icon, .error-text") ||
                /Syntax error in text|Parse error/i.test(svg.textContent || "");
            return error || !box.width || !box.height ? [i + 1] : [];
        })
    """)
    assert not failures, f"{name}: broken or invisible diagrams {failures}"
    # The LEGB bullets must be actual list elements, not flattened prose.
    if FIRST in url:
        rule = "The namespace of the class is not E" if "/en/" in url else "Простір імен класу не є E"
        assert page.locator(".md-content li").filter(has_text=rule).count() == 1
    print(f"{name}: {expected} Mermaid SVGs rendered")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--docs", type=Path, default=Path("docs"))
    parser.add_argument("--site", type=Path, help="Built site/ directory; enables real browser rendering checks")
    args = parser.parse_args()
    counts = {f"{language}{FOLDER}/{name}": check_source(args.docs / f"{language}{FOLDER}/{name}.md")
              for language in ("", "en/") for name in CHAPTERS}
    ukrainian, english = (sum(n for page, n in counts.items() if page.startswith("en/") == flag) for flag in (False, True))
    assert ukrainian >= 30, "the chapters should keep their visual teaching examples"
    assert ukrainian == english, "both languages should have the same diagrams"
    print(f"Source checks passed: {ukrainian} Mermaid diagrams in each language")
    if args.site:
        check_browser(args.site, counts)
