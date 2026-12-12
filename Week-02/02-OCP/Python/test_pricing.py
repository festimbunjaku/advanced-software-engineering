import unittest
from pricing_plans import PercentageDiscount
from pricing_service import PricingService


class PricingTest(unittest.TestCase):
    def test_plans(self):
        pricing = PricingService()
        cases = [
            ("STANDARD", 10000, 10000),
            ("STUDENT", 10000, 9000),
            ("PROFESSOR", 10000, 8000),
            ("ALUMNI", 10000, 8500),
            ("OTHER", 10000, 10000),
            ("STUDENT", 10001, 9000),
            ("STAFF", 10000, 7500),
            ("STAFF", 12345, 9258),
        ]
        for plan, fee, expected in cases:
            with self.subTest(plan=plan, fee=fee):
                self.assertEqual(pricing.price(plan, fee), expected)

    def test_new_plan_needs_only_registration(self):
        pricing = PricingService()
        pricing.register("VISITOR", PercentageDiscount(5))
        self.assertEqual(pricing.price("VISITOR", 10000), 9500)
        self.assertEqual(pricing.price("STUDENT", 10000), 9000)

    def test_percent_must_be_valid(self):
        for percent in (-1, 101):
            with self.subTest(percent=percent):
                with self.assertRaises(ValueError):
                    PercentageDiscount(percent)
