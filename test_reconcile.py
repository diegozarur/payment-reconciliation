import unittest
from reconcile import find_unsettled, merchant_fee_cents

P = lambda i, a: {"payment_id": i, "amount_cents": a}

class FindUnsettled(unittest.TestCase):
    def test_same_id_different_amount_is_unsettled(self):
        self.assertEqual(find_unsettled([P("a", 1000), P("e", 300)], [P("a", 1000), P("e", 30)]), ["e"])

    def test_another_line_with_matching_amount_settles(self):
        self.assertEqual(find_unsettled([P("b", 2500)], [P("b", 2400), P("b", 2500)]), [])

class MerchantFee(unittest.TestCase):
    def test_half_cent_goes_up(self):
        self.assertEqual(merchant_fee_cents(250, "1"), 3)

    def test_decimal_rate_is_exact(self):
        self.assertEqual(merchant_fee_cents(3000, "1.15"), 35)

    def test_negative_amount_rounds_half_away_from_zero(self):
        self.assertEqual(merchant_fee_cents(-250, "1"), -3)

if __name__ == "__main__":
    unittest.main()
