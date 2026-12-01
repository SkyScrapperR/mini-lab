import unittest
from basis import ke_basis, dari_basis


class TesBasis(unittest.TestCase):
    def test_bolak_balik(self):
        for n in range(0, 300):
            for b in (2, 8, 16):
                self.assertEqual(dari_basis(ke_basis(n, b)[0], b), n)

    def test_contoh(self):
        self.assertEqual(ke_basis(156, 2)[0], "10011100")
        self.assertEqual(ke_basis(255, 16)[0], "FF")

    def test_digit_salah(self):
        with self.assertRaises(ValueError):
            dari_basis("102", 2)


if __name__ == "__main__":
    unittest.main()
