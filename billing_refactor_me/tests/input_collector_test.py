import unittest
from unittest import mock
from unittest.mock import patch
from billing_refactor_me.client.input_collector import InputCollector
from billing_refactor_me.client.client_info import Client


class TestInputCollectorClient(unittest.TestCase):

    @patch('builtins.input')
    def test_collect_client_name_correct_input(self, mock_input):
        
        expected_result = "Ivan"
        mock_input.return_value = "Ivan"
        actual_result = InputCollector.collect_client_name()
        self.assertEqual(actual_result, expected_result)

    @patch('builtins.input')
    def test_collect_client_name_no_input(self, mock_input):

        expected_result = "Unknown"
        mock_input.return_value = ""
        actual_result = InputCollector.collect_client_name()
        self.assertEqual(actual_result, expected_result)

    @patch('builtins.input')
    def test_collect_client_name_with_spaces(self, mock_input):

        expected_result = "Ivan"
        mock_input.return_value = "  Ivan   "
        actual_result = InputCollector.collect_client_name()
        self.assertEqual(actual_result, expected_result)

    @patch('builtins.input')
    def test_collect_client_type_correct_input(self, mock_input):
        
        expected_result = "VIP"
        mock_input.return_value = "VIP"
        actual_result = InputCollector.collect_client_type()
        self.assertEqual(actual_result, expected_result)

    @patch('builtins.input')
    def test_collect_client_type_no_input(self, mock_input):

        expected_result = "DEFAULT"
        mock_input.return_value = ""
        actual_result = InputCollector.collect_client_type()
        self.assertEqual(actual_result, expected_result)

    @patch('builtins.input')
    def test_collect_client_type_with_spaces(self, mock_input):

        expected_result = "VIP"
        mock_input.return_value = "  VIP   "
        actual_result = InputCollector.collect_client_type()
        self.assertEqual(actual_result, expected_result)

    @patch('billing_refactor_me.client.input_collector.InputCollector.collect_client_type')
    @patch('billing_refactor_me.client.input_collector.InputCollector.collect_client_name')
    def test_get_client_info(self, mock_client_name, mock_client_type):
        
        expected_result = Client("Ivan", 'VIP')
        mock_client_name.return_value = "Ivan"
        mock_client_type.return_value = "VIP"
        actual_result = InputCollector.get_client_info()
        self.assertEqual(actual_result, expected_result)

class TestInputCollectorItems(unittest.TestCase):

    @patch('builtins.input')
    def test_collect_items_count_correct_input(self, mock_input):

        expected_result = 2
        mock_input.return_value = 2
        actual_result = InputCollector.collect_items_count()
        self.assertEqual(actual_result, expected_result)
    
    @patch('builtins.input')
    @patch('builtins.print')
    def test_collect_items_count_negative_input(self, mock_print, mock_input):
        
        expected_result = "[WARN] Invalid count. Defaulting to 0."
        mock_input.return_value = -10
        InputCollector.collect_items_count()
        self.assertEqual(mock_print.call_args_list[0].args[0], expected_result)

    @patch('builtins.input')
    @patch('builtins.print')
    def test_collect_items_count_wrong_type_input(self, mock_print, mock_input):

        mock_input.return_value = 'ABC'
        expected_result = "[WARN] Invalid count. Defaulting to 0."
        mock_input.return_value = 'ABC'
        InputCollector.collect_items_count()
        self.assertEqual(mock_print.call_args_list[0].args[0], expected_result)

    @patch('builtins.input')
    def test_collect_item_description(self, mock_input):

        expected_result = "Item1"
        mock_input.return_value = "Item1"
        actual_result = InputCollector.collect_item_description(1)
        self.assertEqual(actual_result, expected_result)
    
    @patch('builtins.input')
    def test_collect_item_price(self, mock_input):

        expected_result = 1
        mock_input.return_value = "1"
        actual_result = InputCollector.collect_item_price(1)
        self.assertEqual(actual_result, expected_result)

    @patch('billing_refactor_me.client.input_collector.InputCollector.collect_item_description')
    @patch('billing_refactor_me.client.input_collector.InputCollector.collect_item_price')
    def test_get_item_info(self, mock_item_price, mock_item_description):
        
        expected_result = {"description":"Item1","price":100}
        mock_item_price.return_value = 100
        mock_item_description.return_value = "Item1"
        actual_result = InputCollector.get_item_info(1)
        self.assertEqual(actual_result, expected_result)

    def test_is_item_price_valid_true(self):

        result = InputCollector.is_item_price_valid(1.0)
        self.assertTrue(result)

    @patch('builtins.print') #CHECK FOR BETTER WAY TO STOP PRINT MSG
    def test_is_item_price_valid_wrong_type(self, _):

        result = InputCollector.is_item_price_valid("ABC") # type: ignore
        self.assertFalse(result)

    @patch('builtins.print') #CHECK FOR BETTER WAY TO STOP PRINT MSG
    def test_is_item_price_valid_negative_price(self, _):

        result = InputCollector.is_item_price_valid(-1.0)
        self.assertFalse(result)

    @patch('billing_refactor_me.client.input_collector.InputCollector.get_item_info')
    @patch('billing_refactor_me.client.input_collector.InputCollector.collect_items_count')
    def test_get_items_correct_input(self, mock_collect_items_count, mock_get_item_info):

        expected_result = [{"description":"item1","price":100.0}]
        mock_collect_items_count.return_value = 1
        mock_get_item_info.return_value = {"description":"item1","price":100.0}
        actual_result = InputCollector.get_items()
        self.assertEqual(actual_result, expected_result)
    
    @patch('builtins.print') #CHECK FOR BETTER WAY TO STOP PRINT MSG
    @patch('billing_refactor_me.client.input_collector.InputCollector.get_item_info')
    @patch('billing_refactor_me.client.input_collector.InputCollector.collect_items_count')
    def test_get_items_wrong_price(self, mock_collect_items_count, mock_get_item_info, _):

        expected_result = []
        mock_collect_items_count.return_value = 1
        mock_get_item_info.return_value = {"description":"item1","price":-100.0}
        actual_result = InputCollector.get_items()
        self.assertEqual(actual_result, expected_result)

class TestInputCollectorAmount(unittest.TestCase):

    @patch('builtins.input')
    def test_collect_payment_amount_valid_input(self, mock_input):
        expected_result = 100
        mock_input.return_value = 100
        actual_result = InputCollector.collect_payment_amount()
        self.assertEqual(actual_result, expected_result)

    @patch('builtins.print')
    @patch('builtins.input')
    def test_collect_payment_amount_negative_number(self, mock_input, _):
        expected_result = 0
        mock_input.return_value = -100
        actual_result = InputCollector.collect_payment_amount()
        self.assertEqual(actual_result, expected_result)
    
    @patch('builtins.print')
    @patch('builtins.input')
    def test_collect_payment_amount_wrong_type(self, mock_input, _):
        expected_result = 0
        mock_input.return_value = "WRONG"
        actual_result = InputCollector.collect_payment_amount()
        self.assertEqual(actual_result, expected_result)

if __name__ == "__main__":
    unittest.main()
