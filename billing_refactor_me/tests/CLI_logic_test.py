import unittest
from unittest.mock import patch, MagicMock
from billing_refactor_me.CLI import logic
from billing_refactor_me.db_io import DatabaseIO
from billing_refactor_me.client.report_writer import write_invoice_report

class TestCLILogic(unittest.TestCase):

    @patch('billing_refactor_me.CLI.logic.InvoiceManager')
    def test_add_discount(self, mock_invoice_manager_cls):

        logic.add_discount('VIP', 15)
        mock_invoice_manager_cls.discount_service.add_discount.assert_called_once_with('VIP', 15)

    @patch('billing_refactor_me.db_io.DatabaseIO.add_client')
    def test_add_client(self, mock_db_io_add_client):

        logic.add_client('Gosho', 'VIP')
        mock_db_io_add_client.assert_called_once_with('Gosho', 'VIP')

    @patch('billing_refactor_me.db_io.DatabaseIO.add_item')
    def test_add_item(self, mock_db_io_add_item):

        logic.add_item('Item', 100)
        mock_db_io_add_item.assert_called_once_with('Item', 100)

    @patch('billing_refactor_me.CLI.logic.write_invoice_report')
    @patch('billing_refactor_me.CLI.logic.InvoiceManager')
    @patch('billing_refactor_me.db_io.DatabaseIO.get_all_items_from_bill')
    @patch('billing_refactor_me.db_io.DatabaseIO.get_client_by_id')
    @patch('billing_refactor_me.db_io.DatabaseIO.get_invoice_by_id')
    def test_invoice_report(self, mock_get_invoice, mock_get_client, mock_get_items, mock_invoice_manager_cls, mock_write_report):
        invoice_id = 123
        items = [
            {"name": "item1", "price": 10.0, "quantity": 2},
            {"name": "item2", "price": 5.0, "quantity": 1}
        ]
        mock_get_invoice.return_value = (invoice_id, 456)
        mock_get_client.return_value = (456, 'Alice', 'VIP')
        mock_get_items.return_value = items

        mock_invoice_manager = MagicMock()
        mock_invoice_manager_cls.return_value = mock_invoice_manager
        mock_invoice_manager.discount_service.get_discount.return_value = 0.1
        mock_invoice_manager.calculate_total.return_value = 99.99
        logic.invoice_report(invoice_id)
        mock_write_report.assert_called_once_with('Alice', items, 0.1, 99.99)

    @patch('builtins.print')
    @patch('billing_refactor_me.CLI.logic.DatabaseIO.purchase_item')
    @patch('billing_refactor_me.CLI.logic.InvoiceManager')
    def test_billing_start(self, mock_invoice_manager_cls, *_):
        
        client_name = "Alice"
        items_str = "item1:2,item2:3"
        items = [
            {"name": "item1", "quantity": 2},
            {"name": "item2", "quantity": 3}
        ]
        mock_invoice_manager = MagicMock()
        mock_invoice_manager.invoice_id = 42
        mock_invoice_manager.generate_invoice_summary.return_value = "Summary text"
        mock_invoice_manager_cls.return_value = mock_invoice_manager

        logic.billing_start(client_name, items)

        mock_invoice_manager.generate_invoice_summary.assert_called_once()


if __name__ == "__main__":
    unittest.main()
