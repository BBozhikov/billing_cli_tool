import unittest
from unittest.mock import patch
from billing_refactor_me.billing.invoice_manager import InvoiceManager
from billing_refactor_me.billing.finalizer import InvoiceFinalizer
from billing_refactor_me.client.client_info import Client

class TestInvoiceManager(unittest.TestCase):

    def setUp(self):
        self.client_name = "Bozhidar"
        # self.items = [{'description': 'item1', 'price': 100.0, 'quantity': 1}, {'description': 'item2', 'price': 200.0, 'quanity': 1}]

        # patcher_get_all_items = patch(
        #     "billing_refactor_me.billing.invoice_manager.get_all_items_from_bill",
        #     return_value=[{'description': 'item1', 'price': 100.0, 'quantity': 1}, {'description': 'item2', 'price': 200.0, 'quantity': 1}]
        # )
        # patcher_create_new_invoice = patch(
        #     "billing_refactor_me.billing.invoice_manager.create_new_invoice",
        #     return_value="" # no need to have a return valuie because the function where it is being used is alredy mocked
        # )
        # patcher_apply_discount = patch(
        #     "billing_refactor_me.billing.invoice_manager.InvoiceManager.apply_discount",
        #     return_value=0.05
        # )

        # self.mock_get_all_items = patcher_get_all_items.start()
        # self.mock_create_new_invoice = patcher_create_new_invoice.start()
        # self.mock_apply_discount = patcher_apply_discount.start()

        # self.addCleanup(patcher_get_all_items.stop)
        # self.addCleanup(patcher_create_new_invoice.stop)
        # self.addCleanup(patcher_apply_discount.stop)

        patcher = patch("billing_refactor_me.billing.invoice_manager.DatabaseIO")
        self.MockDatabaseIO = patcher.start()
        self.addCleanup(patcher.stop)

        self.MockDatabaseIO.create_new_invoice.return_value = 123
        self.MockDatabaseIO.get_all_items_from_bill.return_value = [
            {"description": "item1", "price": 100.0, "quantity": 1},
            {"description": "item2", "price": 200.0, "quantity": 1},
        ]
        self.MockDatabaseIO.get_client.return_value = (1, "Bozhidar", "DEFAULT")

        # Create the InvoiceManager (it will use the mocked DatabaseIO)

        self.invoice_manager = InvoiceManager(self.client_name)

    def test_for_successful_inheritance(self):
        self.assertTrue(issubclass(InvoiceManager, InvoiceFinalizer))
    
    def test_items_property_returns_copy(self):
        returned_items = self.invoice_manager.items
        returned_items.append({'description': "item3", 'price': 50.0})
        self.assertNotEqual(len(returned_items), len(self.invoice_manager.items))


    def test_calculate_total(self):
        expected = 228.00
        self.invoice_manager.apply_discount()
        real = self.invoice_manager.calculate_total()

        self.assertEqual(expected, real)

    def test_generate_invoice_summary(self):
        expected = [
            "Client: Bozhidar",
            "Items: [{'description': 'item1', 'price': 100.0, 'quantity': 1}, {'description': 'item2', 'price': 200.0, 'quantity': 1}]",
            "Discount: 5%",
            "Total after discount: 228.00 without taxes"
        ]
        expected = "\n".join(expected)
        self.invoice_manager.apply_discount()
        real = self.invoice_manager.generate_invoice_summary()

        self.assertEqual(expected, real)
