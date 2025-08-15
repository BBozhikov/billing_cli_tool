import unittest
from unittest.mock import patch
import argparse
from billing_refactor_me.CLI import CLI

class TestBillingCLI(unittest.TestCase):

    @patch('billing_refactor_me.CLI.CLI.add_client')
    @patch('argparse.ArgumentParser.parse_args')
    def test_add_client(self, mock_parse_args, mock_add_client):
        mock_parse_args.return_value = argparse.Namespace(command="add_client", name="Gosho", type="VIP")
        CLI.main()
        mock_add_client.assert_called_once_with("Gosho", "VIP")
    
    @patch('billing_refactor_me.CLI.CLI.add_discount')
    @patch('argparse.ArgumentParser.parse_args')
    def test_add_discount(self, mock_parse_args, mock_add_discount):
        mock_parse_args.return_value = argparse.Namespace(command="add_discount", name="Gosho", percentage="100")
        CLI.main()
        mock_add_discount.assert_called_once_with("Gosho", "100")
    
    @patch('billing_refactor_me.CLI.CLI.invoice_report')
    @patch('argparse.ArgumentParser.parse_args')
    def test_invoice_report(self, mock_parse_args, mock_invoice_report):
        mock_parse_args.return_value = argparse.Namespace(command="invoice_report", id="3")
        CLI.main()
        mock_invoice_report.assert_called_once_with("3")
    
    @patch('billing_refactor_me.CLI.CLI.billing_start')
    @patch('argparse.ArgumentParser.parse_args')
    def test_bill(self, mock_parse_args, mock_billing_start):
        mock_parse_args.return_value = argparse.Namespace(command="bill", name="Gosho", items="item")
        CLI.main()
        mock_billing_start.assert_called_once_with("Gosho", "item")


if __name__ == "__main__":
    unittest.main()
