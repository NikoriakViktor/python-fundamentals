"""Regression checks for the OOP mental-model chapter (source and built browser)."""
from __future__ import annotations

import argparse
import ast
import functools
import re
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory

SOURCE = Path("docs/05_oop/patterns/classes_mental_model.md")
CHAPTER = "05_oop/patterns/classes_mental_model/"
FENCE = re.compile(r"^\x60\x60\x60([^\n]*)\n(.*?)^\x60\x60\x60[ \t]*$", re.M | re.S)


def check_source(path: Path) -> int:
    text = path.read_text(encoding="utf-8")
    blocks = list(FENCE.finditer(text))
    assert len(re.findall(r"^\x60\x60\x60", text, re.M)) == len(blocks) * 2, "unbalanced fences"
    diagrams = [m for m in blocks if m.group(1) == "mermaid"]
    assert len(diagrams) >= 30, "the chapter should keep its visual teaching examples"
    for m in blocks:
        lang, body = m.groups()
        line = text[:m.start()].count("\n") + 1
        assert lang, f"unlabelled fence at line {line}"
        assert not re.search(r"[┌┐└┘│─]", body), f"ASCII diagram at line {line}"
        if lang == "python":
            ast.parse(body, filename=f"{path}:{line}")
    prose = FENCE.sub("", text)
    assert not re.search(r"(?m)^(?![-*] |\d+\. )\S.*\n[-*] ", prose), "check blank lines before Markdown lists"
    # Run only the two self-contained examples added in this revision.
    legb = next(m.group(2) for m in blocks if "def show_global(self):" in m.group(2))
    from contextlib import redirect_stdout
    from io import StringIO
    output = StringIO()
    with redirect_stdout(output):
        exec(compile(legb, str(path), "exec"), {})
    assert output.getvalue().splitlines() == ["локальна", "класова", "глобальна"]
    types = next(m.group(2) for m in blocks if "class Fish(Animal):" in m.group(2))
    ns: dict = {}
    exec(compile(types, str(path), "exec"), ns)
    assert isinstance(ns["duck"], ns["Animal"])
    assert not issubclass(ns["Bird"], ns["Fish"])
    print(f"Source checks passed: {len(diagrams)} Mermaid diagrams, {sum(m.group(1) == 'python' for m in blocks)} Python examples")
    return len(diagrams)


def check_browser(site: Path, expected: int) -> None:
    # Serve with the same project-path prefix as GitHub Pages.
    with TemporaryDirectory() as root:
        (Path(root) / "python-fundamentals").symlink_to(site.resolve(), target_is_directory=True)
        handler = functools.partial(SimpleHTTPRequestHandler, directory=root)
        render_on_server(handler, expected)


def render_on_server(handler, expected: int) -> None:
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
                    response = page.goto(f"http://127.0.0.1:{server.server_port}/python-fundamentals/{CHAPTER}")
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
                    assert page.locator(".md-content li").filter(has_text="Простір імен класу не є E").count() == 1
                    print(f"{name}: {expected} Mermaid SVGs rendered")
                    page.close()
                browser.close()
        finally:
            server.shutdown()
            thread.join()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--site", type=Path, help="Built site/ directory; enables real browser rendering checks")
    args = parser.parse_args()
    count = check_source(args.source)
    if args.site:
        check_browser(args.site, count)
