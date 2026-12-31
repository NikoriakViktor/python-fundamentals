import asyncio
import unittest

from promo import Window, rehearse


class PromoTests(unittest.IsolatedAsyncioTestCase):
    def test_boundary(self):
        window = Window(3, 1)
        for instant in (0, 0.25, 0.5):
            self.assertEqual(window.reserve(instant), 0)
        self.assertEqual(window.reserve(0.75), 0.25)
        self.assertEqual(window.reserve(1), 0)
        self.assertEqual(window.reserve(1), 0.25)

    async def test_shift(self):
        result = await rehearse(period=0.01)
        self.assertEqual(result.views, list(range(1000)))
        self.assertLessEqual(result.peak, 20)
        self.assertEqual(sorted(i for i, _ in result.messages), list(range(9)))
        times = [stamp for _, stamp in result.messages]
        for earlier, later in zip(times, times[3:]):
            self.assertGreaterEqual(later, earlier + 0.01)

    async def test_empty(self):
        self.assertEqual((await rehearse(0)).messages, [])

    async def test_shared_task(self):
        calls = []

        async def price():
            calls.append("coffee")
            return 30

        job = price()
        self.assertEqual(calls, [])
        task = asyncio.create_task(job)
        self.assertEqual(await task, 30)
        self.assertEqual(await task, 30)
        self.assertEqual(calls, ["coffee"])
        with self.assertRaises(RuntimeError):
            await job

    async def test_invalid_limits(self):
        with self.assertRaises(ValueError):
            await rehearse(slots=0)
        with self.assertRaises(ValueError):
            Window(0, 1)
