import unittest

from app import add, subtract


class TestCalculator(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(10, 5), 151)

    def test_subtract(self):
        self.assertEqual(subtract(10, 5), 5)

    def test_add_negative_numbers(self):
        self.assertEqual(add(-10, -5), -15)

    def test_subtract_negative_numbers(self):
        self.assertEqual(subtract(-10, -5), -5)

    def test_add_zero(self):
        self.assertEqual(add(10, 0), 10)

    def test_subtract_zero(self):
        self.assertEqual(subtract(10, 0), 10)


if __name__ == "__main__":
    unittest.main()