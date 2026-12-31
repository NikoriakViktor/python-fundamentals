import threading
import unittest

from closing import close_shift


class ClosingTests(unittest.TestCase):
    def tearDown(self):
        self.assertFalse(any(t.name == "receipt-clerk" for t in threading.enumerate()))

    def test_equal_counts_keep_distinct_tables(self):
        for workers in (1, 3):
            with self.subTest(workers=workers):
                self.assertEqual(
                    close_shift({1: 5, 2: 0, 3: 2, 4: 0, 5: 10}, workers),
                    {1: 120, 2: "check guests", 3: 300, 4: "check guests", 5: 60},
                )

    def test_empty_shift(self):
        self.assertEqual(close_shift({}), {})

    def test_unexpected_error_reaches_caller(self):
        with self.assertRaises(TypeError):
            close_shift({1: None})
