# no longer used

import unittest
from unittest.mock import patch, MagicMock
from billing_refactor_me.main import BillingClientApp, BillingAppError


class TestMain(unittest.TestCase):

    @patch('builtins.print')
    @patch("builtins.input", return_value=100)
    @patch('billing_refactor_me.main.write_invoice_report', side_effect=BillingAppError("Write failed"))
    def test_run_handles_write_failure(self, _, mock_input, mock_print):
        with patch('billing_refactor_me.main.InputCollector.get_client_info', return_value=MagicMock(name="Ivan")), \
             patch('billing_refactor_me.main.InputCollector.get_items', return_value=["item1"]), \
             patch('billing_refactor_me.main.InvoiceManager', autospec=True) as MockInvoice:

            invoice = MockInvoice.return_value
            invoice.calculate_total.return_value = 100
            invoice.generate_invoice_summary.return_value = "summary"
            invoice.discount = 5

            BillingClientApp().run()

        self.assertIn("[ERROR] Write failed", [c.args[0] for c in mock_print.call_args_list])
