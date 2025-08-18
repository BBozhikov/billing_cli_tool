import unittest
import argparse
from unittest.mock import patch
from billing_refactor_me.CLI import validations_CLI



class TestCLIvalidation(unittest.TestCase):

    def test_uppercase_str_lower_in(self):

        expected_result = "IVAN"
        actual_result=validations_CLI.uppercase_type("ivan")
        self.assertEqual(expected_result,actual_result)
    
    def test_uppercase_str_upper_in(self):

        expected_result = "IVAN"
        actual_result=validations_CLI.uppercase_type("Ivan")
        self.assertEqual(expected_result,actual_result)
    
    def test_uppercase_str_long(self):

        with self.assertRaises(argparse.ArgumentTypeError):
            validations_CLI.uppercase_type("IvanSIvanSa")

    def test_uppercase_int(self):

        expected_result = '3'
        actual_result=validations_CLI.uppercase_type(3)
        self.assertEqual(expected_result,actual_result)

    @patch('billing_refactor_me.db_io.DatabaseIO.get_all_discount_types')
    def test_valid_discount_check_valid_str(self, mock_get_discounts):
         
        mock_get_discounts.return_value = ["VIP"]
        expected_result = "VIP"
        actual_result=validations_CLI.valid_discount_check("VIP")
        self.assertEqual(expected_result,actual_result)
    
    @patch('billing_refactor_me.db_io.DatabaseIO.get_all_clients')
    def test_valid_discount_check_not_valid_str(self, mock_get_clients):

        mock_get_clients.return_value = ["VIP"]
        with self.assertRaises(argparse.ArgumentTypeError):
            validations_CLI.valid_discount_check("BROKE")

    # @patch('billing_refactor_me.db_io.DatabaseIO.get_all_clients')
    # def test_valid_discount_check_int(self, mock_get_clients):

    #     mock_get_clients.return_value = ["VIP"]
    #     with self.assertRaises(argparse.ArgumentTypeError):
    #         result=validations_CLI.valid_discount_check(3)

    @patch('billing_refactor_me.db_io.DatabaseIO.get_all_clients')
    def test_valid_name_check_valid_str(self, mock_get_clients):

        mock_get_clients.return_value = ["Ivan"]
        expected_result = "Ivan"
        actual_result=validations_CLI.valid_name_check("Ivan")
        self.assertEqual(expected_result,actual_result)

    @patch('billing_refactor_me.db_io.DatabaseIO.get_all_clients')
    def test_valid_name_check_not_valid_str(self, mock_get_clients):

        mock_get_clients.return_value = ["Ivan"]
        with self.assertRaises(argparse.ArgumentTypeError):
            validations_CLI.valid_name_check("Bojo")

    # @patch('billing_refactor_me.db_io.DatabaseIO.get_all_clients')
    # def test_valid_name_check_int(self, mock_get_clients):

    #         mock_get_clients.return_value = ["Ivan",3]
    #         with self.assertRaises(argparse.ArgumentTypeError):
    #             result=validations_CLI.valid_name_check(3)

    def test_valid_price_str_valid(self):

        expected_result = 20
        actual_result=validations_CLI.valid_price("20")
        self.assertEqual(expected_result,actual_result)
    
    def test_valid_price_str_not_valid(self):

        with self.assertRaises(argparse.ArgumentTypeError):
            validations_CLI.valid_price("20a")

    def test_valid_price_str_not_valid(self):

        with self.assertRaises(argparse.ArgumentTypeError):
            validations_CLI.valid_price("-20")

    def test_valid_price_int_valid(self):

        expected_result = 20
        actual_result=validations_CLI.valid_price(20)
        self.assertEqual(expected_result,actual_result)

    def test_valid_price_int_not_valid(self):

        with self.assertRaises(argparse.ArgumentTypeError):
            validations_CLI.valid_price(-20)
    
    def test_valid_percentage_range_str_over_lower_limit(self):

        expected_result = 0
        actual_result=validations_CLI.valid_percantage_range("0")
        self.assertEqual(expected_result,actual_result)
    
    def test_valid_percentage_range_str_under_lower_limit(self):

        with self.assertRaises(argparse.ArgumentTypeError):
            validations_CLI.valid_percantage_range("-1")

    def test_valid_percentage_range_str_under_upper_limit(self):

        expected_result = 100
        actual_result=validations_CLI.valid_percantage_range("100")
        self.assertEqual(expected_result,actual_result)
    
    def test_valid_percentage_range_str_over_upper_limit(self):

        with self.assertRaises(argparse.ArgumentTypeError):
            validations_CLI.valid_percantage_range("101")
    
    def test_valid_percentage_range_str_wrong_type(self):

        with self.assertRaises(argparse.ArgumentTypeError):
            validations_CLI.valid_percantage_range("20a")

    def test_valid_percentage_range_int_over_lower_limit(self):

        expected_result = 0
        actual_result=validations_CLI.valid_percantage_range(0)
        self.assertEqual(expected_result,actual_result)
    
    def test_valid_percentage_range_int_under_lower_limit(self):

        with self.assertRaises(argparse.ArgumentTypeError):
            validations_CLI.valid_percantage_range(-1)

    def test_valid_percentage_range_int_under_upper_limit(self):

        expected_result = 100
        actual_result=validations_CLI.valid_percantage_range(100)
        self.assertEqual(expected_result,actual_result)
    
    def test_valid_percentage_range_int_over_upper_limit(self):

        with self.assertRaises(argparse.ArgumentTypeError):
            validations_CLI.valid_percantage_range(101)

    @patch('billing_refactor_me.db_io.DatabaseIO.get_all_items_available')
    def test_valid_item_name_check_not_valid_str(self, mock_get_items):

        mock_get_items.return_value = ["Item"]
        with self.assertRaises(argparse.ArgumentTypeError):
            validations_CLI.validate_item_name([{"name":"notitem"}])

    def test_valid_item_quantity_check_not_valid_str(self):

        with self.assertRaises(argparse.ArgumentTypeError):
            validations_CLI.validate_item_quantity([{"name":"notitem","quantity":-1}])

    @patch('billing_refactor_me.db_io.DatabaseIO.get_all_items_available')
    def test_validate_item_valid_input(self, mock_get_items):

        mock_get_items.return_value = ["Item"]
        items = "Item:1"
        expected_result = [{"name":"Item","quantity":1}]
        actual_result = validations_CLI.validate_item(items)
        self.assertEqual(expected_result,actual_result)
    
    def test_parse_items(self):

        expected_result = [
            {"name": "Mouse", "quantity": 2},
            {"name": "Keyboard", "quantity": 3},
        ]
        actual_result = validations_CLI.parse_items("mouse:2, keyboard:3")
        self.assertEqual(expected_result,actual_result)

    def test_parse_items_strip_whitespace(self):

        expected_result = [
            {"name": "Mouse", "quantity": 5},
            {"name": "Keyboard", "quantity": 1},
        ]
        actual_result = validations_CLI.parse_items("  mouse  :  5 ,keyboard: 1 ")
        self.assertEqual(expected_result,actual_result)

    def test_parse_items_empty_item_name(self):

        with self.assertRaises(ValueError):
            validations_CLI.parse_items(":3")

    def test_parse_items_missing_colon(self):

        with self.assertRaises(ValueError):
            validations_CLI.parse_items("mouse2, keyboard:3")

    def test_parse_items_invalid_quantity(self):

        with self.assertRaises(ValueError):
            validations_CLI.parse_items("mouse:two, keyboard:3")

    # def test_parse_items_empty_string(self):

    #     self.assertEqual(validations_CLI.parse_items(""), [])