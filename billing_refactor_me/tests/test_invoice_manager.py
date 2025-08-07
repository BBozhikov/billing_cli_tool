import unittest
from billing_refactor_me.billing.invoice_manager import InvoiceManager
from billing_refactor_me.billing.finalizer import InvoiceFinalizer
from billing_refactor_me.client.client_info import Client

class TestInvoiceManager(unittest.TestCase):

    def setUp(self):
        self.client = Client("Asparuh", "LOYAL")
        self.items = [{'description': 'item1', 'price': 100.0}, {'description': 'item2', 'price': 200.0}]

        self.invoice_manager = InvoiceManager(self.client, self.items)

    def test_for_successful_inheritance(self):
        self.assertTrue(issubclass(InvoiceManager, InvoiceFinalizer))
    
    def test_items_property_returns_copy(self):
        returned_items = self.invoice_manager.items
        returned_items.append({'description': "item3", 'price': 50.0})
        self.assertNotEqual(len(returned_items), len(self.invoice_manager.items))


    def test_calculate_total(self):
        expected = 216.00
        self.invoice_manager.apply_discount()
        real = self.invoice_manager.calculate_total()

        self.assertEqual(expected, real)

    def test_generate_invoice_summary(self):
        expected = [
            "Client: Asparuh",
            "Items: [{'description': 'item1', 'price': 100.0}, {'description': 'item2', 'price': 200.0}]",
            "Discount: 10%",
            "Total after discount: 216.00 without taxes"
        ]
        expected = "\n".join(expected)
        self.invoice_manager.apply_discount()
        real = self.invoice_manager.generate_invoice_summary()

        self.assertEqual(expected, real)

    def test_calculate_total_with_full_discount(self):
        self.invoice_manager.discount = 1.0
        self.assertEqual(self.invoice_manager.calculate_total(), 0.0)