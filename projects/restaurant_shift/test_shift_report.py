import asyncio
import unittest

from shift import Result, report


class ShiftTests(unittest.IsolatedAsyncioTestCase):
    async def test_five_kitchens(self):
        self.assertEqual(await report("ABCDE"), [
            (None, "timeout"), ("open", "ok"), ("closed", "ok"),
            (None, "error"), ("open", "ok"),
        ])

    async def test_two_lines_and_input_order(self):
        log = []
        release = asyncio.Event()

        async def call(name):
            log.append(name)
            if name == "A":
                await release.wait()
            if name == "B":
                await asyncio.sleep(0)
                self.assertEqual(log, ["A", "B"])
            if name == "C":
                release.set()
            return name

        rows = await report("ABC", call, seconds=2)
        self.assertEqual(rows, [Result(name, "ok") for name in "ABC"])

    async def test_line_reused_after_timeout(self):
        self.assertEqual(await report("AB", lines=1),
                         [(None, "timeout"), ("open", "ok")])

    async def test_no_lines(self):
        with self.assertRaises(ValueError):
            await report("A", lines=0)

    async def test_programming_errors_are_visible(self):
        async def broken(name):
            raise TypeError(name)

        with self.assertRaises(TypeError):
            await report("A", broken)
