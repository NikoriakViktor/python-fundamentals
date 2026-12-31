"""Local partner menus. Each page describes one serving, in UAH and grams."""

from concurrent.futures import ThreadPoolExecutor, as_completed
from fractions import Fraction
from html.parser import HTMLParser
from typing import NamedTuple


class Serving(NamedTuple):
    price: int
    grams: int

    @property
    def per_100g(self):
        return Fraction(self.price * 100, self.grams)


class MenuParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.fields = {"price": [], "grams": []}

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        name = fields.get("name")
        if tag == "meta" and name in self.fields:
            self.fields[name].append((fields.get("content") or "").strip())


def parse(html):
    parser = MenuParser()
    parser.feed(html)
    parser.close()
    for values in parser.fields.values():
        if len(values) != 1 or not values[0].isdecimal():
            raise ValueError("Expected one integer per field")
    serving = Serving(int(parser.fields["price"][0]), int(parser.fields["grams"][0]))
    if not serving.grams:
        raise ValueError("Missing portion weight")
    return serving


def check(key, fetch):
    for attempt in (1, 2):
        try:
            html = fetch(key, attempt)
            break
        except TimeoutError:
            if attempt == 2:
                return "timeout", None
    try:
        return "ok", parse(html)
    except ValueError:
        return "invalid", None


def collect(keys, fetch, workers=2):
    rows = [None] * len(keys)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = {pool.submit(check, key, fetch): i for i, key in enumerate(keys)}
        for job in as_completed(jobs):
            rows[jobs[job]] = job.result()
    return rows


def compare(previous, current):
    if current is None or previous is None:
        return None
    return current.price - previous.price, current.per_100g - previous.per_100g


PAGES = {
    ("A", "syrnyky"): '<meta name="price" content="54"><meta name="grams" content="180">',
    ("B", "syrnyky"): '<meta name="price" content="0"><meta name="grams" content="50">',
    ("C", "syrnyky"): '<meta name="grams" content="150">',
}


def local_fetch(key, attempt):
    restaurant, dish = key
    if restaurant == "D" or (restaurant == "A" and attempt == 1):
        raise TimeoutError(key)
    return PAGES[key]


if __name__ == "__main__":
    keys = [("A", "syrnyky"), ("B", "syrnyky"), ("C", "syrnyky"), ("D", "syrnyky")]
    yesterday = {("A", "syrnyky"): Serving(45, 150)}
    print("restaurant dish status | change per serving | change per 100 g (UAH)")
    for key, (status, serving) in zip(keys, collect(keys, local_fetch), strict=True):
        change = compare(yesterday.get(key), serving)
        print(*key, status, *(change if change is not None else ("?", "?")))
