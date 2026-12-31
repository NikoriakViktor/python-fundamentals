import unittest

from pipeline import MASKS, analyze, areas, simulate


class CoverageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = simulate(MASKS)

    def test_partial_and_missing(self):
        self.assertEqual(areas(self.rows), (300, 700, 600))
        self.assertEqual([r.status for r in self.rows], ["complete", "complete", "partial", "missing"])

    def test_dry_bridge(self):
        results = simulate(dict(MASKS, bridge=[0] * 4))
        self.assertEqual(areas(results), (300, 1100, 200))
        self.assertEqual(results[-1].status, "complete")

    def test_file_with_no_observations(self):
        bridge = analyze("bridge", "[null, null, null, null]")
        self.assertEqual(bridge.status, "nodata")
        self.assertEqual(bridge.unknown, self.rows[-1].unknown)

    def test_repeated_id_cannot_replace_another(self):
        with self.assertRaises(ValueError):
            areas(self.rows[:-1] + self.rows[:1])

    def test_no_files(self):
        self.assertEqual(areas(simulate({})), (0, 0, 1600))

    def test_invalid_data_reaches_caller(self):
        with self.assertRaisesRegex(ValueError, "mill"):
            simulate(dict(MASKS, mill=[0, 1, 2, 0]))

    def test_invalid_shape(self):
        with self.assertRaises(ValueError):
            analyze("bridge", "[1, 0]")


if __name__ == "__main__":
    unittest.main()
