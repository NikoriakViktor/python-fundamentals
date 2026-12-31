"""A local rehearsal. No HTTP calls or messages leave this program."""

import asyncio
from collections import deque
from dataclasses import dataclass


class Window:
    def __init__(self, limit, period):
        if limit < 1 or period <= 0:
            raise ValueError("Expected positive limits")
        self.limit = limit
        self.period = period
        self.starts = deque()
        self.lock = asyncio.Lock()

    def reserve(self, now):
        """Return a delay, or reserve a start now and return zero."""
        while self.starts and self.starts[0] + self.period <= now:
            self.starts.popleft()
        if len(self.starts) < self.limit:
            self.starts.append(now)
            return 0
        return self.starts[0] + self.period - now

    async def admit(self):
        clock = asyncio.get_running_loop().time
        async with self.lock:
            while True:
                now = clock()
                delay = self.reserve(now)
                if not delay:
                    return now
                await asyncio.sleep(delay)


@dataclass
class Report:
    views: list[int]
    peak: int
    messages: list[tuple[int, float]]


async def rehearse(clients=1000, slots=20, period=1.0):
    if slots < 1 or clients < 0:
        raise ValueError("Invalid capacity or client count")
    gate = asyncio.Semaphore(slots)
    active = peak = 0

    async def menu(number):
        nonlocal active, peak
        async with gate:
            active += 1
            peak = max(peak, active)
            try:
                await asyncio.sleep(0.005)
                return number
            finally:
                active -= 1

    views = await asyncio.gather(*(menu(i) for i in range(clients)))
    # Only the first nine customers placed an order and opted in.
    window = Window(3, period)

    async def notify(number):
        start = await window.admit()
        await asyncio.sleep(0.05)
        return number, start

    messages = await asyncio.gather(*(notify(i) for i in views[:9]))
    return Report(views, peak, sorted(messages, key=lambda pair: pair[1]))


if __name__ == "__main__":
    report = asyncio.run(rehearse())
    print("menu views:", len(report.views), "peak database calls:", report.peak)
    first = report.messages[0][1]
    for customer, stamp in report.messages:
        print(f"SMS simulation: customer {customer}, start +{stamp - first:.3f} s")
