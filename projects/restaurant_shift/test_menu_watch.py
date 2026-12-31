import unittest
from unittest.mock import Mock

from menu_watch import Serving, check, collect, compare, local_fetch, parse


class MenuTests(unittest.TestCase):
    def test_portion_changed(self):
        self.assertEqual(compare(Serving(45, 150), Serving(54, 180)), (9, 0))
        self.assertEqual(compare(Serving(45, 150), Serving(45, 125)), (0, 6))

    def test_repeat_and_error_positions(self):
        keys = [(name, "syrnyky") for name in "BCBAD"]
        free = ("ok", Serving(0, 50))
        for workers in (1, 2):
            self.assertEqual(collect(keys, local_fetch, workers), [
                free, ("invalid", None), free, ("ok", Serving(54, 180)), ("timeout", None)
            ])

    def test_missing_is_unknown(self):
        self.assertIsNone(compare(Serving(45, 150), None))
        self.assertIsNone(compare(None, Serving(0, 50)))

    def test_retries_only_timeout(self):
        fetch = Mock(side_effect=[TimeoutError(), TimeoutError()])
        self.assertEqual(check("D", fetch), ("timeout", None))
        self.assertEqual(fetch.call_count, 2)
        fetch = Mock(return_value="<p>New menu</p>")
        self.assertEqual(check("C", fetch), ("invalid", None))
        fetch.assert_called_once_with("C", 1)

    def test_invalid_page(self):
        price = '<meta name="price" content="45">'
        grams = '<meta name="grams" content="150">'
        for page in [price + price + grams, price + grams * 2, price,
                     price + grams.replace("150", "0"), grams + price.replace("45", "")]:
            with self.assertRaises(ValueError):
                parse(page)

    def test_unexpected_error_is_visible(self):
        with self.assertRaises(KeyError):
            collect([("B", "tea")], local_fetch)
