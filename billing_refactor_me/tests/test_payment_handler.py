import unittest
from billing_refactor_me.billing.payment_handler import PaymentHandler

class TestPaymentHandler(unittest.TestCase):

    def setUp(self):
        self.handler = PaymentHandler(100.00)
    
    def test_correct_amounr_initialization(self):

        correct_amount = 12.00
        handler = PaymentHandler(correct_amount)

        self.assertIsInstance(handler, PaymentHandler)
    
    def test_initialization_with_negative(self):

        negative_amount = - 12.00
        
        with self.assertRaises(ValueError):
            handler = PaymentHandler(negative_amount)
        
    def test_make_partial_payment_return_str(self):

        payment_amount = 10
        expected = "Partial payment received"
        real = self.handler.make_payment(payment_amount)

        self.assertEqual(expected, real)

    def test_make_full_payment_return_str(self):

        payment_amount = 100
        expected = "Payment completed"
        real = self.handler.make_payment(payment_amount)

        self.assertEqual(expected, real)

    def test_make_payment_with_negative_amount(self):

        payment_amount = -20
        
        with self.assertRaises(ValueError):
            self.handler.make_payment(payment_amount)

    def test_make_payment_after_paying_partial_amount(self):

        payment_amount = 10

        expected = 90.00

        self.handler.make_payment(payment_amount)

        self.assertEqual(expected, self.handler.remaining_balance)

    def test_make_zero_payment_raises(self):
        with self.assertRaises(ValueError):
            self.handler.make_payment(0.0)

    def test_reset_payment(self):

        self.handler.make_payment(50)
        self.handler.reset_payment()
        expected = 0.0

        self.assertEqual(expected, self.handler.amount_paid)

    def test_remaining_balance_never_negative(self):

        expected = 0.0

        self.handler.make_payment(150.0)
        self.assertEqual(self.handler.remaining_balance, expected)
