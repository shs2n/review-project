import unittest
from calculate import calculate_discount


class TestCalculateDiscount(unittest.TestCase):

    def test_vip(self):
        self.assertEqual(calculate_discount(100, "vip"), 80)

    def test_new(self):
        self.assertEqual(calculate_discount(100, "new"), 95)

    def test_regular(self):
        self.assertEqual(calculate_discount(100, "regular"), 100)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_discount(-5, "vip")

    def test_zero_price(self):
        self.assertEqual(calculate_discount(0, "vip"), 0)


if __name__ == "__main__":
    unittest.main()