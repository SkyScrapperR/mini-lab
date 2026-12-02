import unittest
from statistik import baca_data, median, modus, ringkasan


class TestStatistik(unittest.TestCase):
    def test_baca(self):
        self.assertEqual(baca_data("1, 2 3"), [1.0, 2.0, 3.0])
        with self.assertRaises(ValueError):
            baca_data("a b")

    def test_median(self):
        self.assertEqual(median([3, 1, 2]), 2)
        self.assertEqual(median([4, 1, 3, 2]), 2.5)

    def test_modus(self):
        self.assertEqual(modus([1, 2, 2, 3]), [2])
        self.assertEqual(modus([1, 1, 2, 2]), [1, 2])
        self.assertEqual(modus([1, 2, 3]), [])

    def test_ringkasan(self):
        r = ringkasan([6, 7, 7, 8, 9])
        self.assertEqual(r["rata-rata"], 7.4)
        self.assertEqual(r["jangkauan"], 3)


if __name__ == "__main__":
    unittest.main()
