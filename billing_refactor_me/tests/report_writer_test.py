import unittest
from unittest.mock import patch, mock_open, MagicMock
from billing_refactor_me.client.report_writer import write_invoice_report


class TestWriteInvoiceReport(unittest.TestCase):

    def setUp(self):
        self.client_name = "Alice"
        self.items = [
            {"description": "item1", "price": 10.0, "quantity": 2},
            {"description": "item2", "price": 20.0, "quantity": 1}
        ]
        self.discount = 0.1
        self.total_after_discount = 27.0

    @patch("pathlib.Path.mkdir")
    @patch("pathlib.Path.exists", return_value=False)
    @patch("billing_refactor_me.client.report_writer.open", new_callable=mock_open)
    @patch("billing_refactor_me.client.report_writer.csv.writer")
    def test_writes_header_and_data_row_when_file_does_not_exist(self, mock_csv_writer, *_):
        
        expected_result = [["Client", "Items Count", "Total Before Discount", "Discount (%)", "Total After Discount"],
                ["Alice", 2, "40.00", "10", "27.00"]]
        mock_writer = MagicMock()
        mock_csv_writer.return_value = mock_writer
        write_invoice_report(
            self.client_name,
            self.items,
            self.discount,
            self.total_after_discount
        )
        actual_result = [call[0][0] for call in mock_writer.writerow.call_args_list]
        self.assertEqual(actual_result, expected_result)

    @patch("pathlib.Path.mkdir")
    @patch("pathlib.Path.exists", return_value=True)
    @patch("billing_refactor_me.client.report_writer.open", new_callable=mock_open)
    @patch("billing_refactor_me.client.report_writer.csv.writer")
    def test_writes_only_data_when_file_exists(self, mock_csv_writer, *_):
        
        expected_result = [["Alice", 2, "40.00", "10", "27.00"]]
        mock_writer = MagicMock()
        mock_csv_writer.return_value = mock_writer

        write_invoice_report(
            self.client_name,
            self.items,
            self.discount,
            self.total_after_discount
        )
        actual_result = [call[0][0] for call in mock_writer.writerow.call_args_list]
        self.assertEqual(actual_result, expected_result)


if __name__ == "__main__":
    unittest.main()
