import unittest
from calculator import calculate_final_price


class TestCalculator(unittest.TestCase):
    def test_standard_discount(self):
        self.assertEqual(calculate_final_price(100, 20), 80.0)

    def test_decimal_rounding(self):
        self.assertEqual(calculate_final_price(49.99, 15), 42.49)

    def test_invalid_discount_raises_error(self):
        with self.assertRaises(ValueError):
            calculate_final_price(100, 150)

    def test_negative_price_raises_error(self):
        with self.assertRaises(ValueError):
            calculate_final_price(-10, 15)


if __name__ == "__main__":
    unittest.main()
