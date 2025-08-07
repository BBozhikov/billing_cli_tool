import unittest
from billing_refactor_me.client.client_info import Client


class TestCLient(unittest.TestCase):

    def test_client_creation(self):
        
        client = Client("Ivan", "VIP")
        self.assertTrue(isinstance(client, Client))


if __name__ == "__main__":
    unittest.main()
