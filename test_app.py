import unittest
from app import calculate_total


class TestBilling(unittest.TestCase):

    def test_total(self):
        self.assertEqual(calculate_total(500, 2), 1000)

    def test_zero_quantity(self):
        self.assertEqual(calculate_total(500, 0), 0)

    def test_multiple_items(self):
        self.assertEqual(calculate_total(100, 5), 500)


if __name__ == "__main__":
    unittest.main()
