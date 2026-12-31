"""Smachno night shift. Each input is a completed delivery in whole minutes."""

from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from multiprocessing import get_context
from time import perf_counter
from typing import NamedTuple


class Totals(NamedTuple):
    minutes: int
    trips: int
    late: int

    @property
    def mean(self):
        return self.minutes / self.trips if self.trips else None

    @property
    def late_share(self):
        return self.late / self.trips if self.trips else None


def subtotal(batch):
    minutes = trips = late = 0
    for duration in batch:
        if type(duration) is not int or duration < 0:
            raise ValueError("Expected whole nonnegative minutes")
        minutes += duration
        trips += 1
        if duration > 20:
            late += 1
    return Totals(minutes, trips, late)


def combine(parts):
    minutes = trips = late = 0
    for part in parts:
        minutes += part.minutes
        trips += part.trips
        late += part.late
    return Totals(minutes, trips, late)


def calculate(batches, mode, workers=2):
    if mode == "loop":
        return combine(map(subtotal, batches))
    if mode == "threads":
        pool = ThreadPoolExecutor(max_workers=workers)
    elif mode == "processes":
        pool = ProcessPoolExecutor(max_workers=workers, mp_context=get_context("spawn"))
    else:
        raise ValueError(mode)
    with pool:
        return combine(pool.map(subtotal, batches))


def experiment(batches):
    expected = subtotal(trip for batch in batches for trip in batch)
    print("trips", expected.trips, "mean", expected.mean, "late share", expected.late_share)
    for mode in ("loop", "threads", "processes"):
        start = perf_counter()
        actual = calculate(batches, mode)
        elapsed = perf_counter() - start
        assert actual == expected
        print(f"{mode:10} {elapsed:.6f} s")


if __name__ == "__main__":
    districts = [[10], [30, 30, 30], []]
    experiment(districts)
    # Same trips, different batch sizes. Prepare the data before starting the timer.
    trips = [10, 30, 30, 30] * 50_000
    for width in (500, 50_000):
        print("batch size", width)
        experiment([trips[i:i + width] for i in range(0, len(trips), width)])
