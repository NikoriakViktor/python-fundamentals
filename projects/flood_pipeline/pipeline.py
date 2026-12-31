"""Offline exercise with four non-overlapping, synthetic 2 x 2 masks."""

from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, ThreadPoolExecutor, wait
from dataclasses import dataclass
import json
from multiprocessing import get_context
from pathlib import Path
from tempfile import TemporaryDirectory

EXPECTED = ("school", "hamlet", "mill", "bridge")
MASKS = {
    "school": [1, 0, 0, 1],
    "hamlet": [0, 0, 0, 0],
    "mill": [1, None, 0, None],
}
CELL_M2 = 100


@dataclass(frozen=True)
class Tile:
    name: str
    wet: int
    dry: int
    unknown: int
    status: str


def load(folder, name):
    # The fixture mimics a local cache. A missing file has a known footprint.
    return (folder / f"{name}.json").read_text(encoding="utf-8")


def analyze(name, text):
    cells = json.loads(text)
    if not isinstance(cells, list) or len(cells) != 4:
        raise ValueError(f"{name}: expected four cells")
    for value in cells:
        if value is not None and (type(value) is not int or value not in (0, 1)):
            raise ValueError(f"{name}: expected 0, 1 or null")
    missing = cells.count(None)
    status = "nodata" if missing == 4 else "partial" if missing else "complete"
    return Tile(name, cells.count(1), cells.count(0), missing, status)


def areas(rows):
    if sorted(row.name for row in rows) != sorted(EXPECTED):
        raise ValueError("Missing, unexpected or duplicate tile ID")
    return tuple(sum(getattr(row, field) for row in rows) * CELL_M2
                 for field in ("wet", "dry", "unknown"))


def run(folder):
    rows = {}
    with ThreadPoolExecutor(4) as readers, ProcessPoolExecutor(
        2, mp_context=get_context("spawn")
    ) as workers:
        pending = {readers.submit(load, folder, name): ("read", name) for name in EXPECTED}
        while pending:
            done, _ = wait(pending, return_when=FIRST_COMPLETED)
            for job in done:
                stage, name = pending.pop(job)
                if stage == "read":
                    try:
                        text = job.result()
                    except FileNotFoundError:
                        rows[name] = Tile(name, 0, 0, 4, "missing")
                    else:
                        pending[workers.submit(analyze, name, text)] = ("count", name)
                else:
                    rows[name] = job.result()
    return [rows[name] for name in EXPECTED]


def simulate(masks):
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        for name in EXPECTED:
            if name in masks:
                (folder / f"{name}.json").write_text(json.dumps(masks[name]), encoding="utf-8")
        return run(folder)


if __name__ == "__main__":
    results = simulate(MASKS)
    for row in results:
        print(row)
    print("wet, dry, unknown (m²)", areas(results))
