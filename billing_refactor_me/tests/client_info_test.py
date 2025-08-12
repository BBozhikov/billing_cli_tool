import unittest
from billing_refactor_me.client.client_info import Client


class TestCLient(unittest.TestCase):

    def test_client_creation(self):
        
        client = Client("Ivan", "VIP")
        self.assertTrue(isinstance(client, Client))

    def test_client_parameter_name(self):
        
        expected_result = "Ivan"
        client = Client("Ivan", "VIP")
        actual_result = client.name
        self.assertEqual (actual_result, expected_result)

    def test_client_parameter_client_type(self):
        
        expected_result = "VIP"
        client = Client("Ivan", "VIP")
        actual_result = client.client_type
        self.assertEqual (actual_result, expected_result)

if __name__ == "__main__":
    unittest.main()
