import unittest

from checkout import order_total


class OrderTotalTests(unittest.TestCase):
    def test_empty_order(self):
        self.assertEqual(order_total(0), 0)

    def test_small_order(self):
        self.assertEqual(order_total(100_000), 150_000)

    def test_just_below_free_delivery(self):
        self.assertEqual(order_total(499_999), 549_999)

    def test_at_free_delivery_threshold(self):
        self.assertEqual(order_total(500_000), 500_000)

    def test_just_above_free_delivery(self):
        self.assertEqual(order_total(500_001), 500_001)

    def test_negative_subtotal(self):
        with self.assertRaises(ValueError):
            order_total(-1)


if __name__ == "__main__":
    unittest.main()
