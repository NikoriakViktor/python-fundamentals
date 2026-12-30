"""Generate mkdocs.yml (with nav from page titles) for a book. Usage: python tools/gen_mkdocs.py .  (run from the repo root after adding or renaming pages)"""
import json, re, sys
from pathlib import Path

root = Path(sys.argv[1]).resolve(); docs = root / "docs"
BOOKS = {
 "python-fundamentals": dict(
   name="Основи Python — Viktor Nikoriak",
   desc="Відкрита книга українською: Python від першої програми до ООП, алгоритмів і конкурентності. Інтерактивні схеми та ноутбуки Google Colab.",
   parts=[("Початок роботи", "01_start"), ("Основи мови", "02_basics"), ("Функції", "functions"),
          ("Програма: модулі, винятки, файли", "program"), ("Функціональний Python", "functional"),
          ("Надійна програма: ресурси, текст, тести", "reliable"), ("ООП і патерни", "05_oop"),
          ("Алгоритми та структури даних", "06_algorithms"), ("Конкурентність", "07_concurrency"),
          ("Інтерактивні схеми", "interactive"), ("Довідник", "reference")]),
 "data-science-visualization": dict(
   name="Data Science і візуалізація: від pandas до Dash — Viktor Nikoriak",
   desc="Відкрита книга українською: аналіз і візуалізація даних від pandas до дашборда на Dash — на реальних українських датасетах.",
   parts=None),
}
cfg = BOOKS[root.name]
SUB = {"projects": "Практичні завдання", "patterns": "Патерни й схеми за задачами", "diagrams": "Діаграми",
       "python_core": "Python Core", "reference": "Довідник", "interactive": "Інтерактивні схеми"}

PATTERN_GROUPS = {
    "Від функції до конвеєра": [
        "pattern_01_callback.md",
        "pattern_02_factory.md",
        "pattern_03_decorator.md",
        "pattern_04_pipeline.md",
        "pattern_05_pure_functions.md"
    ],
    "Класи й протоколи Python": [
        "classes_mental_model.md",
        "classes_model_functions.md",
        "classes_model_type.md",
        "classes_model_lifecycle.md",
        "classes_map_data.md",
        "classes_map_behavior.md",
        "classes_map_errors.md",
        "titanic_uml_classes.md",
        "titanic_uml_inheritance.md",
        "cars_uml_encapsulation.md",
        "cars_uml_descriptors.md",
        "pattern_01_descriptor.md",
        "pattern_05_container.md",
        "pattern_01_iterator.md",
        "pattern_04_callable_object.md"
    ],
    "Як розподілити відповідальність": [
        "pattern_02_value_object.md",
        "pattern_01_factory_method.md",
        "pattern_01_state_machine.md",
        "pattern_03_strategy.md",
        "pattern_03_composition.md",
        "pattern_01_template_method.md",
        "pattern_02_mixin.md"
    ],
    "Архітектура проєкту": [
        "pattern_01_dependency_injection.md",
        "pattern_02_service_aggregate.md",
        "pattern_01_facade.md",
        "pattern_template_method_analytics.md",
        "analytics_architecture.md",
        "solid_principles.md"
    ]
}

# Folders 03_functions and 04_program feed two parts of the story each, and the addresses of their pages stay the same.
# Every part answers the question the part before it ends with. Modules, exceptions and files need only plain functions;
# context managers and pytest need decorators and generators. A str is a page, a tuple is a submenu (label, English label, pages).
STORY = {
    "functions": ("03_functions", ["01_functions.ipynb", "02_functions_abstraction.ipynb", "02a_args_kwargs.ipynb", "02a_unpacking.ipynb", "02a_parameter_kinds.ipynb", "02a_call_errors.ipynb", "02a_mutable_default.ipynb",
                                   "02b_four_patterns.ipynb", "03_namespaces_legb.ipynb"],
                  ["index.md", "01_functions_args.ipynb", "01a_args_kwargs.ipynb", "02_namespaces_legb.ipynb"]),
    "program": ("04_program", ["01_modules_stdlib.ipynb", "01a_command_line.ipynb", "03_exceptions.ipynb", "05_files_json.ipynb",
                               ("Шпаргалки", "Field guides", ["02_modules_summary.ipynb", "04_exceptions_summary.ipynb",
                                                              "06_files_json_summary.ipynb"])],
                ["index.md", "01_modules_stdlib.ipynb", "02_exceptions.ipynb", "03_files_json.ipynb"]),
    "functional": ("03_functions", ["04_function_objects.ipynb", "05_decorators.ipynb", "06_decorators_architecture.ipynb",
                                    "07_iterators_generators.ipynb", "07a_generator_pipeline.ipynb", "08_streaming_transactions.ipynb",
                                    "08a_ndjson_csv_files.ipynb", "08b_transaction_pipeline.ipynb", "08c_one_pass_memory.ipynb", "08d_lazy_tools_pause.ipynb",
                                    "09_iterators_advanced.ipynb", "09a_loop_patterns.ipynb", "10_recursion.ipynb",
                                    ("Функціональний дизайн", "Functional design",
                                     ["11_higher_order_functions.ipynb", "11a_map_filter_reduce.ipynb", "12_callbacks_closures.ipynb",
                                      "13_function_pipeline.ipynb", "14_pure_core.ipynb", "04_first_class_functions.ipynb"])],
                   ["03_first_class.ipynb", "04_decorators.ipynb", "05_iterators_generators.ipynb",
                    "06_streaming.ipynb", "07_recursion.ipynb"]),
    "reliable": ("04_program", ["07_context_managers.ipynb", "context_manager_scheme.md", "context_manager_pattern.md",
                                "08_regex.ipynb", "09_pytest.ipynb", "10_type_hints.ipynb", "10a_mypy.ipynb", "10b_typed_dict.ipynb"],
                 ["04_context_managers.ipynb", "05_regex.ipynb", "06_pytest.ipynb", "07_type_hints.ipynb"]),
}

def title(p: Path) -> str:
    if p.suffix == ".ipynb":
        nb = json.loads(p.read_text(encoding="utf-8"))
        text = "\n".join("".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "markdown")
    else:
        text = p.read_text(encoding="utf-8")
    m = re.search(r"^#\s+(.+)$", text, re.M)
    t = m.group(1) if m else p.stem.replace("_", " ")
    t = re.sub(r"[`*]", "", t)
    t = re.sub(r"^[^\wА-Яа-яІіЇїЄєҐґ(]+", "", t).strip()   # leading emoji
    return t.replace('"', "'")

def entries(folder: Path, indent: int):
    out = []; pad = " " * indent
    idx = folder / "index.md"
    if idx.exists() and folder != docs: out.append(f'{pad}- {folder.relative_to(docs).as_posix()}/index.md')  # the root index is «Про книгу» already
    ORDER = {"01_start": ["install_python.md", "01_first_program.ipynb", "environment_setup.md", "python_mental_model.md", "zen_of_python.md",
                          "pycharm.md", "vscode.md", "jupyter.md", "colab.md", "troubleshooting.md"]}
    order = ORDER.get(folder.name, [])
    key = lambda p: (order.index(p.name) if p.name in order else len(order), p.name)
    section = folder.relative_to(docs).as_posix()
    if section in ("practice/02_basics", "en/practice/02_basics"):
        before = {"09_errors_imports.ipynb": "01z", "08_loops_for_while.ipynb": "06z", "10_files_formats.ipynb": "07z"}
        key = lambda p: before.get(p.name, p.name)
    if section in ("02_basics", "en/02_basics"):   # loops come right after lists, and the address stays the same
        key = lambda p: "08z" if p.name == "12_loops_for_while.ipynb" else p.name
    if section in ("05_oop", "en/05_oop"):   # descriptors grow out of @property (07c), and their address stays the same
        key = lambda p: "07d" if p.name == "07a_descriptors.ipynb" else p.name
    if section == "01_start" and (docs / "learning_path.md").is_file():
        out.append(f'{pad}- "План вивчення Python": learning_path.md')
    if section in ("05_oop/patterns", "en/05_oop/patterns"):
        english_groups = {
            "Від функції до конвеєра": "From functions to pipelines",
            "Класи й протоколи Python": "Classes and Python protocols",
            "Як розподілити відповідальність": "Dividing responsibilities",
            "Архітектура проєкту": "Project architecture",
        }
        grouped = set()
        for label, names in PATTERN_GROUPS.items():
            pages = [folder / name for name in names if (folder / name).is_file()]
            if section.startswith("en/"):
                label = english_groups.get(label, label)
            if pages:
                out.append(f'{pad}- "{label}":')
            for page in pages:
                grouped.add(page)
                out.append(f'{pad}  - "{title(page)}": {page.relative_to(docs).as_posix()}')
        # Keep newly added diagrams visible before they receive a group.
        for page in sorted(folder.glob("*.md")):
            if page not in grouped and page != idx:
                out.append(f'{pad}- "{title(page)}": {page.relative_to(docs).as_posix()}')
        return out
    for p in sorted(folder.iterdir(), key=key):
        if p.is_file() and p.suffix in (".md", ".ipynb") and p.name != "index.md":
            out.append(f'{pad}- "{title(p)}": {p.relative_to(docs).as_posix()}')
    for p in sorted(folder.iterdir()):
        if p.is_dir() and any(q.suffix in (".md", ".ipynb") for q in p.rglob("*")) and p.name not in ("img", "stylesheets", "javascripts", "classes"):
            label = "Projects" if section == "en/02_basics" and p.name == "projects" else SUB.get(p.name, p.name)
            if section == "en/06_algorithms" and p.name == "diagrams":
                label = "Diagrams"
            if section == "en/05_oop" and p.name == "patterns":
                label = "Patterns by problem"
            out.append(f'{pad}- "{label}":'); out += entries(p, indent + 2)
    return out

def story(base: Path, part: str, indent: int, practice=False):
    folder, theory, exercises = STORY[part]
    folder = (base / "practice" if practice else base) / folder
    def lines(names, pad):
        out = []
        for n in names:
            if isinstance(n, tuple):
                out.append(f'{pad}- "{n[1] if base.name == "en" else n[0]}":'); out += lines(n[2], pad + "  ")
            elif n == "index.md":
                out.append(f"{pad}- {(folder / n).relative_to(docs).as_posix()}")
            else:
                out.append(f'{pad}- "{title(folder / n)}": {(folder / n).relative_to(docs).as_posix()}')
        return out
    return lines(exercises if practice else theory, " " * indent)

def flat(names):
    return [q for n in names for q in (flat(n[2]) if isinstance(n, tuple) else [n])]

for base in (docs, docs / "en"):   # a page left out of STORY would silently vanish from the menu
    for f in ("03_functions", "04_program"):
        for where, i in ((base / f, 1), (base / "practice" / f, 2)):
            if root.name == "python-fundamentals" and where.is_dir():
                listed = {n for v in STORY.values() if v[0] == f for n in flat(v[i])}
                there = {p.name for p in where.iterdir() if p.suffix in (".md", ".ipynb")}
                assert listed == there, f"{where}: update STORY, {sorted(listed ^ there)}"

nav = ["nav:", "  - Про книгу: index.md"]   # the way back to nikoriak.dev is the menu bar in overrides/main.html
if cfg["parts"]:
    for label, d in cfg["parts"]:
        nav.append(f'  - "{label}":')
        if d in STORY:
            nav += story(docs, d, 4) + ['    - "Практика":'] + story(docs, d, 6, practice=True)
            continue
        nav += entries(docs / d, 4)
        if (docs / "practice" / d).is_dir():   # practice goes right after the theory of its part
            nav.append('    - "Практика":'); nav += entries(docs / "practice" / d, 6)
else:
    nav += [l for l in entries(docs, 2) if not l.strip().startswith("- index.md")]
if cfg["parts"] and (docs / "en").is_dir():
    nav.append('  - "English":')
    nav.append('    - "Python Fundamentals": en/index.md')
    nav.append('    - "Learning path": en/learning_path.md')
    nav.append('    - "Getting started": en/01_start/index.md')
    for item in entries(docs / "en" / "01_start", 4):
        if not item.endswith("en/01_start/index.md"):
            nav.append(item)
    for label, folder in (("Language Fundamentals", "02_basics"), ("Practice — Language Fundamentals", "practice/02_basics"),
                          ("Functions", "functions"), ("Programs: modules, exceptions, files", "program"),
                          ("Functional Python", "functional"), ("Reliable programs: resources, text, tests", "reliable"),
                          ("Object-Oriented Programming", "05_oop"),
                          ("Practice — Object-Oriented Programming", "practice/05_oop"),
                          ("Algorithms and Data Structures", "06_algorithms"),
                          ("Practice — Algorithms and Data Structures", "practice/06_algorithms"),
                          ("Concurrency", "07_concurrency"),
                          ("Practice — Concurrency", "practice/07_concurrency")):
        if folder in STORY:
            nav += [f'    - "{label}":'] + story(docs / "en", folder, 6)
            nav += [f'    - "Practice — {label.split(":")[0]}":'] + story(docs / "en", folder, 6, practice=True)
        elif (docs / "en" / folder).is_dir():
            nav.append(f'    - "{label}":')
            nav += entries(docs / "en" / folder, 6)
    if (docs / "en/interactive/index.md").is_file():
        nav.append('    - "Interactive diagrams": en/interactive/index.md')
repo = root.name
yml = f"""site_name: "{cfg['name']}"
site_description: "{cfg['desc']}"
site_author: Viktor Nikoriak
site_url: https://nikoriak.dev/{repo}/
repo_url: https://github.com/NikoriakViktor/{repo}
repo_name: NikoriakViktor/{repo}
edit_uri: edit/main/docs/
copyright: '© 2026 Viktor Nikoriak · текст — <a href="https://creativecommons.org/licenses/by/4.0/deed.uk">CC BY 4.0</a>, код — MIT'
docs_dir: docs

theme:
  name: material
  custom_dir: overrides
  language: uk
  features:
    - navigation.tabs
    - navigation.sections
    - navigation.indexes
    - navigation.path
    - navigation.prune
    - navigation.footer
    - navigation.top
    - toc.follow
    - search.highlight
    - search.suggest
    - content.code.copy
    - content.action.edit
  palette:
    - media: "(prefers-color-scheme: light)"
      scheme: default
      primary: indigo
      accent: indigo
      toggle:
        icon: material/weather-night
        name: Темна тема
    - media: "(prefers-color-scheme: dark)"
      scheme: slate
      primary: indigo
      accent: indigo
      toggle:
        icon: material/weather-sunny
        name: Світла тема

markdown_extensions:
  - pymdownx.superfences:
      custom_fences:
        - name: mermaid
          class: mermaid
          format: !!python/name:pymdownx.superfences.fence_code_format
  - pymdownx.highlight:
      anchor_linenums: true
  - pymdownx.inlinehilite
  - admonition
  - pymdownx.details
  - pymdownx.tabbed:
      alternate_style: true
  - attr_list
  - md_in_html
  - tables
  - toc:
      permalink: true
      # keep Cyrillic in heading ids («## 0. Що таке патерн» → #0-що-таке-патерн), as the book's links expect;
      # the default slugify drops non-ASCII letters (→ #0, #_1)
      slugify: !!python/object/apply:pymdownx.slugs.slugify
        kwds:
          case: lower

extra_css:
  - stylesheets/extra.css
  - stylesheets/notebooks.css
  - stylesheets/share.css
extra_javascript:
  - javascripts/sidebars.js
  - javascripts/share.js

# Two builders read this file. Zensical (main) ignores `hooks:` and the search options below:
# after `zensical build` run tools/postbuild_links.py (it does notebook_links.py's job).
# MkDocs (fallback, requirements-mkdocs.txt) runs the hooks; postbuild_links.py then changes nothing.
hooks:
  - tools/mkdocs_hooks/uk_search.py
  - tools/mkdocs_hooks/notebook_links.py

plugins:
  - search:
      lang: en
      pipeline: [stemmer, stopWordFilter, trimmer]
  - mkdocs-jupyter:
      include: ["*.ipynb"]
      include_source: true
      execute: false
      include_requirejs: true

extra:
  homepage: https://nikoriak.dev/
  telegram:           # the buttons under every page (overrides/partials/reader_feedback.html); an empty value hides its button
    channel: https://t.me/nikoriak_dev
    group: https://t.me/nikoriak_dev_chat
    author: https://t.me/nikoriak_dev?direct    # messages to the channel; when empty, the button opens the contact page
  social:
    - icon: fontawesome/brands/github
      link: https://github.com/NikoriakViktor

validation:
  nav:
    omitted_files: warn
  links:
    not_found: warn

"""
(root / "mkdocs.yml").write_text(yml + "\n".join(nav) + "\n", encoding="utf-8")
print("\n".join(nav))
