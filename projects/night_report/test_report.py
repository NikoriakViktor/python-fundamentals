import unittest

from report import Totals, calculate, combine, subtotal


class NightReportTests(unittest.TestCase):
    def test_districts_have_different_weights(self):
        for mode in ("loop", "threads", "processes"):
            with self.subTest(mode=mode):
                result = calculate([[10], [30, 30, 30], []], mode)
                self.assertEqual(result, Totals(100, 4, 3))
                self.assertEqual(result.mean, 25)
                self.assertEqual(result.late_share, 0.75)

    def test_empty_shift(self):
        for batches in ([], [[], []]):
            result = calculate(batches, "processes")
            self.assertIsNone(result.mean)
            self.assertIsNone(result.late_share)

    def test_zero_and_boundary(self):
        result = subtotal([0, 20])
        self.assertEqual(result.mean, 10)
        self.assertEqual(result.late_share, 0)

    def test_any_split_preserves_totals(self):
        trips = [0, 10, 20, 21, 33]
        for i in range(len(trips) + 1):
            parts = [subtotal(trips[:i]), subtotal(trips[i:])]
            self.assertEqual(combine(parts), Totals(84, 5, 2))

    def test_worker_failure_is_visible(self):
        with self.assertRaises(ValueError):
            calculate([[10], [-1]], "processes")
