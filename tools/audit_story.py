"""Check bilingual story coverage and reading order. Dialogue needs human review."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def prose(path):
    raw = path.read_text(encoding="utf-8")
    if path.suffix == ".ipynb":
        raw = "\n".join("".join(c["source"]) for c in json.loads(raw)["cells"]
                        if c["cell_type"] == "markdown")
    return re.sub(r"```.*?```", "", raw, flags=re.S)


# English combines these six lessons into two longer notebooks.
COMBINED = {
    **{f"02_basics/01_{s}": "02_basics/01_variables_and_types"
       for s in ("vb_types", "vc_conversion", "vd_operators")},
    **{f"07_concurrency/06{s}": "07_concurrency/06_asyncio"
       for s in ("a_event_loop", "b_backend", "c_promo")},
}
BEATS = [
    ("03_functions/01_functions", "2019", "2019"),
    ("03_functions/04_function_objects", "перший день карантину", "first day of lockdown"),
    ("03_functions/11_higher_order_functions", "після карантину", "after lockdown"),
    ("05_oop/02_classes_titanic_lab", "Титаніком", "Titanic"),
    ("05_oop/05e_dispatch", "Автобус рушає", "bus pulls away"),
    ("05_oop/09_analytics_engine_project", "19:10", "7:10 p.m."),
    ("06_algorithms/17d_dispatch_package", "І сьогодні?", "Tonight too?"),
    ("07_concurrency/01_concurrency_intro", "ліхтаря", "streetlight"),
    ("07_concurrency/05_flood_pipeline_lab", "домалювала кота", "drew a cat"),
    ("07_concurrency/06c_promo", "Чай о сьомій", "Tea at seven"),
    ("07_concurrency/06c_promo", "маленьку парасольку", "little umbrella"),
    ("07_concurrency/06c_promo", "співбесіді", "at the interview"),
    ("07_concurrency/06c_promo", "склад вибірки", "composition of your sample"),
    ("07_concurrency/06c_promo", "роботу аналітикинею", "work as a data analyst"),
    ("07_concurrency/06c_promo", "чотири дні", "four days"),
    ("07_concurrency/06c_promo", "йду до війська", "joining the army"),
    ("07_concurrency/06c_promo", "на фронт", "to the front"),
    ("07_concurrency/06c_promo", "кіноклубі", "our film club"),
    ("07_concurrency/06c_promo", "порожня клітинка", "empty cell"),
]


def main():
    pages = {p.relative_to(DOCS).as_posix(): prose(p) for p in DOCS.rglob("*")
             if p.suffix in (".md", ".ipynb") and ".ipynb_checkpoints" not in p.parts}
    nav = (ROOT / "mkdocs.yml").read_text(encoding="utf-8").splitlines()
    order = {}
    for line in nav:
        path = line.rsplit(": ", 1)[-1].strip()
        if path in pages:
            order.setdefault(path, len(order))
    ua = {p for p in pages if p.startswith("0")}
    en = {p[3:] for p in pages if p.startswith("en/0")}
    expected = {COMBINED.get(p[:-6], p[:-6]) + ".ipynb" if p.endswith(".ipynb") else p
                for p in ua}
    if expected != en:
        raise ValueError(f"Unpaired chapter files: {sorted(expected ^ en)}")
    for lang, prefix in enumerate(("", "en/")):
        previous = (-1, -1)
        for chapter, *anchors in BEATS:
            name = COMBINED.get(chapter, chapter) if lang else chapter
            path = prefix + name + ".ipynb"
            index = order[path]
            start = previous[1] + 1 if index == previous[0] else 0
            pos = pages[path].find(anchors[lang], start)
            if pos < 0 or (index, pos) <= previous:
                raise ValueError(f"Missing or out of order in {path}: {anchors[lang]}")
            previous = index, pos
    print(f"{len(pages)} sources, {len(ua)} UA / {len(en)} EN chapter files, "
          f"{len(BEATS)} ordered story markers per language")


if __name__ == "__main__":
    main()
