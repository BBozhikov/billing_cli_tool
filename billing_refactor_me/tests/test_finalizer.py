import unittest
from billing_refactor_me.billing.finalizer import InvoiceFinalizer

class TestFinalizeer(unittest.TestCase):

    def setUp(self) -> None:
        self.invoice_finalizer = InvoiceFinalizer()

    def test_initialization_status(self):
        expected = "VALID"
        real = self.invoice_finalizer.status

        self.assertEqual(expected, real)

    def test_status_setter(self):
        expected = "CANCELLED"
        self.invoice_finalizer.status = "CANCELLED"
        real = self.invoice_finalizer.status

        self.assertEqual(expected, real)

    def test_cancel_invoice(self):
        expected = "CANCELLED"
        self.invoice_finalizer.cancel_invoice()
        real = self.invoice_finalizer.status

        self.assertEqual(expected, real)