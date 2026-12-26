"""HTML-версії файлів з UML книги: відкриваються в браузері, діаграми вже намальовані (SVG).

    pip install markdown playwright && playwright install chromium
    python tools/classes_pages/build_uml_html.py --mermaid шлях/до/mermaid.min.js

mermaid.min.js (версія 11): https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js

Джерела — .md у docs/ (переважно docs/05_oop/patterns/), результат — .html у docs/interactive/
з назвою зі списку FILES. Сім глав ментальної моделі класів — одна сторінка. Посилання між цими файлами переписуються з .md на .html;
решта відносних посилань перераховується від docs/interactive/.
"""
import argparse
import html
import os
import pathlib
import re

import markdown
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]            # корінь репозиторію
DOCS = ROOT / "docs"
OUT = DOCS / "interactive"                                    # куди пишуться .html
MAP = OUT / "classes_object_map.html"
INDEX = OUT / "class_diagrams_patterns.html"
# (джерело .md відносно docs/, назва .html у docs/interactive/); кортеж джерел складається в одну сторінку
FILES = [
    ("05_oop/patterns/index.md", "class_diagrams_patterns.html"),
    ("05_oop/patterns/solid_principles.md", "solid_principles.html"),
    ("05_oop/patterns/pattern_01_callback.md", "pattern_01_callback.html"),
    ("05_oop/patterns/pattern_02_factory.md", "pattern_02_factory.html"),
    ("05_oop/patterns/pattern_03_decorator.md", "pattern_03_decorator.html"),
    ("05_oop/patterns/pattern_04_pipeline.md", "pattern_04_pipeline.html"),
    ("05_oop/patterns/pattern_05_pure_functions.md", "pattern_05_pure_functions.html"),
    (tuple(f"05_oop/patterns/{name}.md" for name in (
        "classes_mental_model", "classes_model_functions", "classes_model_type", "classes_model_lifecycle",
        "classes_map_data", "classes_map_behavior", "classes_map_errors")), "classes_mental_model.html"),
    ("05_oop/patterns/pattern_01_factory_method.md", "pattern_01_factory_method.html"),
    ("05_oop/patterns/pattern_02_service_aggregate.md", "pattern_02_service_aggregate.html"),
    ("05_oop/patterns/titanic_uml_classes.md", "titanic_uml_classes.html"),
    ("05_oop/patterns/pattern_01_template_method.md", "pattern_01_template_method.html"),
    ("05_oop/patterns/pattern_02_mixin.md", "pattern_02_mixin.html"),
    ("05_oop/patterns/pattern_03_composition.md", "pattern_03_composition.html"),
    ("05_oop/patterns/titanic_uml_inheritance.md", "titanic_uml_inheritance.html"),
    ("05_oop/patterns/cars_uml_encapsulation.md", "cars_uml_encapsulation.html"),
    ("05_oop/patterns/pattern_01_state_machine.md", "pattern_01_state_machine.html"),
    ("05_oop/patterns/cars_uml_descriptors.md", "cars_uml_descriptors.html"),
    ("05_oop/patterns/pattern_01_descriptor.md", "pattern_01_descriptor.html"),
    ("05_oop/patterns/pattern_02_value_object.md", "pattern_02_value_object.html"),
    ("05_oop/patterns/pattern_03_strategy.md", "pattern_03_strategy.html"),
    ("05_oop/patterns/pattern_04_callable_object.md", "pattern_04_callable_object.html"),
    ("05_oop/patterns/pattern_05_container.md", "pattern_05_container.html"),
    ("05_oop/patterns/pattern_01_iterator.md", "pattern_01_iterator.html"),
    ("05_oop/patterns/pattern_01_dependency_injection.md", "pattern_01_dependency_injection.html"),
    ("05_oop/patterns/pattern_01_facade.md", "pattern_01_facade.html"),
    ("04_program/context_manager_pattern.md", "pattern_context_manager.html"),
    ("05_oop/patterns/pattern_template_method_analytics.md", "pattern_template_method_analytics.html"),
]
DONE = {(DOCS / (src if isinstance(src, str) else src[0])).resolve(): name for src, name in FILES}

CSS = """
:root{--ink:#1f2328;--muted:#6a737d;--line:#d0d7de}
*{box-sizing:border-box}body{margin:0;background:#f7f7f5;color:var(--ink);font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.top{position:sticky;top:0;z-index:5;background:#1f2328;color:#fff;padding:8px 24px;font-size:14px;display:flex;gap:18px;flex-wrap:wrap}
.top a{color:#fff;text-decoration:none;opacity:.9}.top a:hover{opacity:1;text-decoration:underline}
main{max-width:1100px;margin:0 auto;padding:12px 28px 60px;background:#fff;border-left:1px solid var(--line);border-right:1px solid var(--line);min-height:100vh}
h1{font-size:28px;margin:18px 0 10px}h2{font-size:22px;margin:30px 0 10px;padding-bottom:4px;border-bottom:1px solid var(--line)}h3{font-size:18px;margin:22px 0 8px}
a{color:#1c6ed6}code,pre{font-variant-ligatures:none;font-feature-settings:"liga" 0,"calt" 0}
code{font-family:ui-monospace,"Cascadia Code",Consolas,monospace;font-size:.9em;background:#f1f3f5;padding:1px 5px;border-radius:5px}
pre{background:#f6f8fa;border:1px solid #eaecef;border-radius:8px;padding:12px 14px;overflow:auto;font-size:14px;line-height:1.45}pre code{background:none;padding:0}
blockquote{margin:12px 0;padding:6px 14px;border-left:4px solid #bac8ff;background:#f4f7ff;color:#334}
table{border-collapse:collapse;margin:12px 0;font-size:14.5px;display:block;overflow:auto}th,td{border:1px solid var(--line);padding:6px 10px;vertical-align:top}th{background:#f6f8fa}
.diagram{margin:14px 0;padding:12px;border:1px solid var(--line);border-radius:10px;background:#fff;overflow:auto;text-align:center}.diagram svg{max-width:100%;height:auto}
details.src{margin-top:6px;text-align:left;font-size:13px;color:var(--muted)}details.src pre{font-size:12.5px}
hr{border:0;border-top:1px solid var(--line);margin:24px 0}
.gen{color:var(--muted);font-size:12.5px;margin-top:30px}
"""


def slugify(text, sep):
    """Якорі як на GitHub: малі літери, без розділових знаків, пробіл → дефіс."""
    text = re.sub(r"<[^>]+>", "", text).strip().lower()
    text = re.sub(r"[^\w\- ]", "", text, flags=re.UNICODE)
    return text.replace(" ", sep)


FRONT = re.compile(r"\A---\n.*?\n---\n+", re.S)                      # title і description для пошуку


def source(path):
    return FRONT.sub("", path.read_text(encoding="utf-8"))


def rel(target, start):
    return pathlib.Path(os.path.relpath(target, start)).as_posix()


# наступні глави спільної сторінки — посилання на їхній заголовок
for src, name in FILES:
    for part in ([] if isinstance(src, str) else src[1:]):
        heading = source(DOCS / part).split("\n", 1)[0].lstrip("# ")
        DONE[(DOCS / part).resolve()] = f"{name}#{slugify(heading, '-')}"


def fix_links(body, src):
    """Посилання з .md (у docs/...) переписуються так, щоб працювати з docs/interactive/."""
    def repl(m):
        href = m.group(1)
        if re.match(r"^[a-z]+:", href) or href.startswith("#"):
            return m.group(0)
        path, _, anchor = href.partition("#")
        target = (src.parent / html.unescape(path)).resolve()
        if target in DONE:
            path = DONE[target]
        elif path:
            path = rel(target, OUT)
        return f'href="{path}{"#" + anchor if anchor else ""}"'
    return re.sub(r'href="([^"]+)"', repl, body)


def render(md_paths, page):
    md_path = md_paths[0]
    text = "\n\n---\n\n".join(source(p) for p in md_paths)
    blocks = []

    def keep(m):
        blocks.append(m.group(1))
        return f"\n\nMERMAIDBLOCK{len(blocks) - 1}\n\n"
    text = re.sub(r"```mermaid\n(.*?)```", keep, text, flags=re.S)
    # рядки цитати-шапки («> Розділ книги … / > Як читати …») — кожен з нового рядка
    text = re.sub(r"^(>[^\n]*\S)\n(?=>[ ]?\S)", r"\1<br>\n", text, flags=re.M)
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists", "toc"],
                             extension_configs={"toc": {"slugify": slugify}})
    for i, code in enumerate(blocks):
        svg = page.evaluate("async ([id, c]) => (await mermaid.render(id, c)).svg", [f"m{i}", code])
        figure = (f'<div class="diagram">{svg}<details class="src"><summary>код діаграми (Mermaid)</summary>'
                  f'<pre><code>{html.escape(code)}</code></pre></details></div>')
        body = body.replace(f"<p>MERMAIDBLOCK{i}</p>", figure)
    body = fix_links(body, md_path)
    # у таблицях Markdown «|» всередині коду екранують як «\|»; GitHub прибирає «\», python-markdown — ні
    body = re.sub(r"<code>(.*?)</code>", lambda m: "<code>" + m.group(1).replace("\\|", "|") + "</code>", body, flags=re.S)
    title = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S)
    title = re.sub(r"<[^>]+>", "", title.group(1)) if title else md_path.stem
    to_index = rel(INDEX, OUT)
    to_map = rel(MAP, OUT)
    to_md = rel(md_path, OUT)
    return (f'<!DOCTYPE html>\n<html lang="uk"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1"><title>{html.escape(title)}</title>'
            f'<style>{CSS}</style></head><body>'
            f'<nav class="top"><a href="{to_index}">📐 Зміст: UML і патерни</a><a href="{to_map}">🧭 Карта класів</a>'
            f'<a href="{to_map}#arch">🏗️ Архітектура</a><a href="{to_md}">Markdown-версія</a></nav>'
            f'<main>{body}<p class="gen">HTML згенеровано з <code>{md_path.name}</code> скриптом '
            f'<code>tools/classes_pages/build_uml_html.py</code>; діаграми намальовано Mermaid заздалегідь, інтернет не потрібен.</p></main></body></html>\n'), len(blocks)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mermaid", required=True, help="шлях до mermaid.min.js (v11)")
    js = pathlib.Path(ap.parse_args().mermaid).read_text(encoding="utf-8")
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.set_content("<html><body></body></html>")
        page.add_script_tag(content=js)
        page.evaluate("mermaid.initialize({startOnLoad:false, theme:'default', securityLevel:'strict'})")
        total = 0
        for src, name in FILES:
            out, n = render([DOCS / part for part in ([src] if isinstance(src, str) else src)], page)
            (OUT / name).write_text(out, encoding="utf-8")
            total += n
        browser.close()
    print(f"html: {len(FILES)} файлів, діаграм: {total}")


if __name__ == "__main__":
    main()
