import unittest
from billing_refactor_me.billing.totals import TotalsCalculator

class TestTotalsCalclulator(unittest.TestCase):

    def setUp(self):
        self.calculator = TotalsCalculator(0.2)
        self.items = self.items = [{'description': 'item1', 'price': 100.0}, {'description': 'item2', 'price': 200.0}]

    def test_successful_initialization(self):

        calculator1 = TotalsCalculator(0.2)

        self.assertIsNotNone(calculator1)

    def test_initialization_with_wrong_range(self):

        with self.assertRaises(ValueError):
            calculator1 = TotalsCalculator(100)

    def test_calculator_gross_total(self):

        expected = 300

        real = self.calculator.calculate_gross_total(self.items)

        self.assertEqual(expected, real)

    def test_calculator_gross_total_with_empty_dict(self):

        expected = 0
        test_dict = {}
        real = self.calculator.calculate_gross_total(test_dict) # type: ignore

        self.assertEqual(expected, real)

    def test_calculate_net_total(self):
        expected = 240
        gross_amount_to_test = 300
        real = self.calculator.calculate_net_total(gross_amount_to_test)

        self.assertEqual(expected, real)
