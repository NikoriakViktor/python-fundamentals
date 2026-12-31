"""Five kitchens, two lines. Python 3.11+, no network required."""

import asyncio
from typing import NamedTuple


class Result(NamedTuple):
    status: str | None
    outcome: str


async def kitchen(name):
    if name == "A":
        await asyncio.Event().wait()  # No reply until the caller cancels.
    if name == "D":
        raise ConnectionError(name)
    await asyncio.sleep(0)
    return "closed" if name == "C" else "open"


async def report(names, call=kitchen, *, lines=2, seconds=0.2):
    if lines < 1:
        raise ValueError("At least one phone line is required")
    available = asyncio.Semaphore(lines)

    async def check(name):
        async with available:
            try:
                async with asyncio.timeout(seconds):
                    status = await call(name)
            except TimeoutError:
                return Result(None, "timeout")
            except ConnectionError:
                return Result(None, "error")
            return Result(status, "ok")

    return await asyncio.gather(*(check(name) for name in names))


if __name__ == "__main__":
    names = "ABCDE"
    for name, result in zip(names, asyncio.run(report(names)), strict=True):
        print(name, result.status, result.outcome)
