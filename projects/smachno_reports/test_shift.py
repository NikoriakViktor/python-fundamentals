from dataclasses import FrozenInstanceError
from unittest import TestCase

from shift import Sale, Shift, largest, mean_receipt, revenue


class ShiftTests(TestCase):
    def test_same_total_different_histories(self):
        a = (Sale(7, 100), Sale(8, 250))
        b = (Sale(7, 175), Sale(8, 175))
        self.assertEqual(revenue(a), revenue(b))
        self.assertEqual((largest(a), largest(b)), (250, 175))

    def test_replay_and_conflict(self):
        shift = Shift()
        self.assertTrue(shift.record(Sale(7, 100)))
        self.assertFalse(shift.record(Sale(7, 100)))
        with self.assertRaises(ValueError):
            shift.record(Sale(7, 150))
        self.assertEqual(shift.snapshot(), (Sale(7, 100),))

    def test_empty_and_free(self):
        shift = Shift()
        self.assertIsNone(mean_receipt(shift.snapshot()))
        self.assertIsNone(largest(shift.snapshot()))
        shift.record(Sale(1, 0))
        self.assertEqual(largest(shift.snapshot()), 0)
        self.assertEqual(mean_receipt(shift.snapshot()), 0)
        shift.record(Sale(2, 90))
        self.assertEqual(mean_receipt(shift.snapshot()), 45)

    def test_snapshot_is_stable(self):
        shift = Shift()
        shift.record(Sale(7, 100))
        before = shift.snapshot()
        shift.record(Sale(8, 100))
        self.assertEqual(revenue(before), 100)
        self.assertEqual(revenue(shift.snapshot()), 200)
        with self.assertRaises(FrozenInstanceError):
            before[0].amount = 25

    def test_reject_bad_records(self):
        for args in [(0, 10), (True, 1), (2, False), (2, -1), (3, 0.5)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                Sale(*args)
