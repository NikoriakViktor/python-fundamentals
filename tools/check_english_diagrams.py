"""Exercise every English walkthrough and verify its navigation after postbuild."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

site = Path("site").resolve()
root = site / "en/interactive"
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    for width in (390, 1280):
        page.set_viewport_size({"width": width, "height": 820})
        total = 0
        for path in sorted(root.rglob("*.html")):
            if path == root / "index.html":
                continue
            page.goto(path.as_uri())
            for href in page.locator("a").evaluate_all("links => links.map(a => a.getAttribute('href'))"):
                target = site / href.split("/python-fundamentals/")[1] if href.startswith("https:") else path.parent / href
                assert (target / "index.html" if target.is_dir() else target).is_file(), (path, href)
            if path.name == "index.html":
                page.fill("input", "dEcImAl")
                assert page.locator(".grid a:visible").all_text_contents() == ["Decimal"]
                page.fill("input", "")
                assert page.locator(".grid a:visible").count() == 57
                continue
            total += page.evaluate("""() => {
                function check(ok) { if (!ok) throw Error(location.href) }
                let count = 0
                document.querySelectorAll("article").forEach((a,i) => {
                    document.querySelectorAll("#choices button")[i]?.click()
                    check(!a.hidden)
                    const [prev,next,reset] = a.querySelectorAll("footer button")
                    const cards = a.querySelectorAll("section")
                    check(prev.disabled && cards.length >= 2)
                    cards.forEach((card,j) => {
                        if (j) next.click()
                        check(!card.hidden && document.documentElement.scrollWidth <= innerWidth)
                        count++
                    })
                    check(next.disabled)
                    prev.click()
                    check(!cards[cards.length-2].hidden)
                    reset.click()
                    check(!cards[0].hidden)
                })
                check(count > 0)
                return count
            }""")
        assert not errors, errors
        print(f"{width}px: {total} steps verified")
    browser.close()
