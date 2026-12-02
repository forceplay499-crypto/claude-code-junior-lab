import unittest

from checkout import order_breakdown, order_total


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


class OrderBreakdownTests(unittest.TestCase):
    def test_empty_order(self):
        self.assertEqual(
            order_breakdown(0), {"subtotal": 0, "delivery": 0, "total": 0}
        )

    def test_small_order_pays_delivery(self):
        self.assertEqual(
            order_breakdown(100_000),
            {"subtotal": 100_000, "delivery": 50_000, "total": 150_000},
        )

    def test_just_below_free_delivery(self):
        self.assertEqual(order_breakdown(499_999)["delivery"], 50_000)

    def test_at_free_delivery_threshold(self):
        self.assertEqual(
            order_breakdown(500_000),
            {"subtotal": 500_000, "delivery": 0, "total": 500_000},
        )

    def test_negative_subtotal(self):
        with self.assertRaises(ValueError):
            order_breakdown(-1)

    def test_total_is_subtotal_plus_delivery(self):
        for subtotal in (0, 1, 100_000, 499_999, 500_000, 500_001):
            with self.subTest(subtotal=subtotal):
                result = order_breakdown(subtotal)
                self.assertEqual(result["total"], result["subtotal"] + result["delivery"])
                self.assertEqual(result["total"], order_total(subtotal))


if __name__ == "__main__":
    unittest.main()
