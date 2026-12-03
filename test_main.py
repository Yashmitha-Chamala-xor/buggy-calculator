import unittest

from main import add, divide, multiply, subtract


class CalculatorTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(8, 2), 10)

    def test_subtract(self):
        self.assertEqual(subtract(8, 2), 6)

    def test_multiply(self):
        self.assertEqual(multiply(8, 2), 16)

    def test_divide(self):
        self.assertEqual(divide(8, 2), 4)

    def test_divide_by_zero_raises(self):
        with self.assertRaises(ZeroDivisionError):
            divide(8, 0)


if __name__ == "__main__":
    unittest.main()
