"""Build the English interactive companion from traces and the book's examples."""
from html import escape
from pathlib import Path
import re

HERE = Path(__file__).parent
DOCS = Path("docs/en")


def traces():
    topics = {}
    for line in (HERE / "traces.txt").read_text().splitlines():
        if not line:
            continue
        if "~" not in line:
            key, title, question, lesson = line.split("|")
            scenarios = []
            topics[key] = (title, question, lesson, scenarios)
        else:
            label, *steps = line.split("|")
            scenarios.append((label, [step.replace("\\n", "\n").split("~") for step in steps]))
    return topics


def pattern(key):
    lesson = "05_oop/patterns/" + key
    # A full chapter has several examples, so its short walkthrough is kept beside this script.
    short = HERE / "patterns" / (key + ".md")
    text = (short if short.is_file() else DOCS / (lesson + ".md")).read_text()
    title, question = text.split("\n\n")[:2]
    decision = text.split("## Follow the decision\n\n")[1].split("\n\n")[0]
    challenge = text.split("## Change one requirement\n\n")[1].split("\n\n")[0]
    graph = text.split("```mermaid\n")[1].split("```")[0]
    edges = []
    for line in graph.splitlines():
        if "<|--" in line:
            parent, child = line.split(" <|-- ")
            edges.append(f"{child} → inherits from → {parent}")
        elif "-->" in line:
            source, target = line.split("-->")
            if target.startswith("|"):
                _, label, target = target.split("|")
                source += "→ " + label + " "
            edges.append(f"{source.strip()} → {target.strip()}")
    code = text.split("```python\n")[1].split("```")[0].strip()
    body, sep, tests = code.partition("\nassert ")
    steps = [
        ("Trace the relationships", "\n".join(edges), decision),
        ("Predict the result", body, "Which lines make the decision? Predict what the example will do."),
        ("Check your prediction", ("assert " + tests) if sep else code, challenge),
    ]
    for extra in text.split("\n## Step: ")[1:]:
        heading, example = extra.split("\n\n```python\n", 1)
        snippet, note = example.split("\n```\n\n", 1)
        steps.append((heading, snippet, note.split("\n\n", 1)[0].strip()))
    return title[2:], question, lesson, [("Design walkthrough", steps)]


def panel(label, steps, number):
    tabs, cards = [], []
    for i, (heading, code, note) in enumerate(steps):
        tabs.append(f'<button aria-pressed="{str(i == 0).lower()}">{i+1} · {escape(heading)}</button>')
        if " → " in code and heading.startswith("Trace the relationships"):
            rows = ["<div>" + " → ".join(f"<b>{escape(n)}</b>" for n in row.split(" → "))
                    + "</div>" for row in code.splitlines()]
            example = '<div class="map">' + "".join(rows) + "</div>"
        else:
            example = f"<pre><code>{escape(code)}</code></pre>"
        hidden = " hidden" if i else ""
        cards.append(f'<section{hidden}><small>STEP {i+1} OF {len(steps)}</small>'
                     f'<h2>{escape(heading)}</h2>{example}<p>{escape(note)}</p></section>')
    return (f'<article{" hidden" if number else ""}><div class="steps">{"".join(tabs)}</div>'
            f'<div aria-live="polite">{"".join(cards)}</div>'
            '<footer><button disabled>Previous</button><button>Next step</button>'
            '<button>Restart</button></footer></article>')


def build(site, book):
    root = site / "en/interactive"
    (root / "classes").mkdir(parents=True, exist_ok=True)
    template = (HERE / "page.html").read_text()
    base = book + "en/interactive/"

    def save(key, title, question, lesson, scenarios, extra=""):
        links = '<a href="' + base + '">All diagrams</a>'
        if lesson:
            links += f'<a href="{book}en/{lesson}/">Read lesson</a>'
        if key.startswith("classes/") and key != "classes/index":
            links += f'<a href="{base}classes/index.html">Class explorer</a>'
        links += f'<a href="{book}interactive/{key}.html" lang="en">Ukrainian version</a>'
        buttons = "".join(f'<button aria-pressed="{str(i == 0).lower()}">{escape(label)}</button>'
                          for i, (label, _) in enumerate(scenarios)) if len(scenarios) > 1 else ""
        if key == "cars_uml_encapsulation":
            extra += '<div id="rental"></div><script src="../../assets/rental.js"></script>'
        if key == "pattern_05_container":
            extra += '<div id="smachno"></div><script src="../../assets/smachno.js"></script>'
        if key == "pattern_02_value_object":
            extra += '<div id="repeat-order"></div><script src="../../assets/repeat-order.js"></script>'
        if key == "pattern_01_descriptor":
            extra += '<div id="rates"></div><script src="../../assets/rates.js"></script>'
        if key == "pattern_01_template_method":
            extra += '<div id="dispatch"></div><script src="../../assets/dispatch.js"></script>'
        if key == "solid_principles":
            extra += '<div id="receipt-copy"></div><script src="../../assets/receipt-copy.js"></script>'
        panels = "".join(panel(label, steps, i) for i, (label, steps) in enumerate(scenarios))
        if key == "flow_06_dispatch_lookup":
            panels = '<div id="dispatch-quiz"></div><script src="../../assets/dispatch-quiz.js"></script>' + panels
        html = template.replace("@URL@", base + key + ".html").replace("@NAV@", links)
        html = html.replace("@TITLE@", escape(title)).replace("@QUESTION@", escape(question))
        summary = f"{title}. {question}" if lesson else question
        if key.startswith("classes/") and scenarios:
            summary = f"Explore Python {title} with a worked example. " + scenarios[0][1][-1][-1]
        html = html.replace("@SUMMARY@", escape(summary))
        html = html.replace("@BUTTONS@", buttons).replace("@CONTENT@", panels + extra)
        if re.search("[А-Яа-яІіЇїЄє]", html):
            raise ValueError(f"Untranslated text in {key}")
        (root / (key + ".html")).write_text(html)

    topics = traces()
    catalog = (DOCS / "interactive/index.md").read_text()
    keys = set(re.findall(r"/en/interactive/([\w/]+)\.html", catalog))
    original = Path("docs/interactive")
    if keys != set(re.findall(r"\]\(([\w/]+)\.html\)", (original / "index.md").read_text())):
        raise ValueError("English diagram catalog differs from the original")
    for key in keys - {"classes/index"}:
        save(key, *(topics[key] if key in topics else pattern(key)))

    profiles = {}
    for row in (HERE / "classes.txt").read_text().splitlines():
        name, setup, expression, result, explanation = row.split("|")
        profiles[name] = f'<a href="{name}.html">{name}</a>'
        steps = [("Set up", setup.replace("\\n", "\n"), "Run this setup in a fresh Python script."),
                 ("Predict", expression, "What value or exception do you expect?"),
                 ("Reveal", result, explanation)]
        save("classes/" + name, name, f"How does {name} behave in this example?", "",
             [("Example", steps)])
    if set(profiles) | {"index"} != {p.stem for p in (original / "classes").glob("*.html")}:
        raise ValueError("English class profiles differ from the original")
    save("classes/index", "Python class and tool explorer",
         "Choose a class, function or module to predict how a short Python example behaves.", "", [],
         '<label>Filter by name <input type="search"></label><p role="status"></p><div class="grid">'
         + "".join(profiles[k] for k in sorted(profiles, key=str.lower)) + "</div>")
