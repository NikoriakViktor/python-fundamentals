from unittest import TestCase

from receipts import issue_copy, utf8_output
from shift import Sale, Shift, revenue


class ReceiptTests(TestCase):
    def test_paper_failure_then_retry(self):
        shift = Shift()
        sale = Sale(7, 180)
        shift.record(sale)
        before = shift.snapshot()

        def empty_tray(text):
            raise OSError("Out of paper")

        with self.assertRaises(OSError):
            issue_copy(sale, empty_tray)
        self.assertEqual(shift.snapshot(), before)
        printed = []
        issue_copy(sale, printed.append)
        self.assertEqual(printed, ["№7 · 180 UAH"])
        self.assertEqual(shift.snapshot(), before)
        self.assertEqual(revenue(shift.snapshot()), 180)

    def test_text_and_binary_outputs_agree(self):
        messages = []
        printer = bytearray()
        sale = Sale(8, 0)
        issue_copy(sale, messages.append)
        issue_copy(sale, utf8_output(printer.extend))
        self.assertEqual(messages, ["№8 · 0 UAH"])
        self.assertEqual(printer.decode("utf-8"), messages[0])

    def test_unadapted_binary_output_rejects_text(self):
        with self.assertRaises(TypeError):
            issue_copy(Sale(9, 200), bytearray().extend)

    def test_device_error_surfaces_through_adapter(self):
        def offline(data):
            raise ConnectionError("Offline")

        with self.assertRaises(ConnectionError):
            issue_copy(Sale(10, 90), utf8_output(offline))
