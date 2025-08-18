"""
Module for managing invoice operations such as applying discounts,
calculating totals, and generating invoice summaries.
"""

from typing import List, Dict
from billing_refactor_me.client.client_info import Client
from billing_refactor_me.billing.finalizer import InvoiceFinalizer
from billing_refactor_me.billing.totals import TotalsCalculator
from billing_refactor_me.billing.discount_service import DiscountService
from billing_refactor_me.db_io import get_all_items_from_bill, get_client, create_new_invoice

DEFAULT_DISCOUNT: float = 0.05


class InvoiceManager(InvoiceFinalizer):
    """
    Handles the lifecycle of an invoice, including client details,
    item list, discount application, total calculation, and summary generation.
    """


    discount_service = DiscountService(DEFAULT_DISCOUNT) # shared across all instances - singleton


    def __init__(self, client_name, tax_rate: float = 0.2):
        """
        Initializes the InvoiceManager with client info, item list, and tax rate.

        Args:
            client (Client): The client for whom the invoice is generated.
            items (List[Dict[str, float]]): A list of items with their prices.
            tax_rate (float, optional): The tax rate to apply. Defaults to 0.2.
        """
        self.invoice_id = create_new_invoice(client_name)
        self._client = client_name
        self._items = []
        super().__init__()
        self._total_calc = TotalsCalculator(tax_rate)
        self._discount = DEFAULT_DISCOUNT

    @property
    def items(self) -> List:
        """
        Returns a copy of the invoice items.

        Returns:
            List[Dict[str, float]]: A list of item-price dictionaries.
        """
        return self._items.copy()

    @property
    def discount(self):
        """
        Gets the currently applied discount rate.

        Returns:
            float: The discount as a float between 0.0 and 1.0.
        """
        return self._discount

    @discount.setter
    def discount(self, value):
        """
        Sets a new discount rate.

        Args:
            value (float): Discount rate between 0.0 and 1.0.
        """
        self._discount = value

    def checkout_products(self):
        self._items = get_all_items_from_bill(self.invoice_id)

    def calculate_total(self) -> float:
        """
        Calculates the total amount after applying discount and tax.

        Returns:
            float: The final invoice total.
        """
        self.checkout_products()
        self.apply_discount()
        subtotal = self._total_calc.calculate_gross_total(self.items)
        subtotal_after_discount = subtotal * (1 - self.discount)
        return self._total_calc.calculate_net_total(subtotal_after_discount)

    def apply_discount(self) -> None:
        """
        Applies a discount based on the client's type using DiscountService.
        """
        client = get_client(self._client)
        new_discount = self.discount_service.get_discount(client[2])

        self._discount = new_discount

    def generate_invoice_summary(self) -> str:
        """
        Generates a string summary of the invoice including client name,
        items, applied discount, and final total.

        Returns:
            List: A formatted invoice summary on multiple lines.
        """
        self.checkout_products()
        self.apply_discount()
        summary = [
            f"Client: {self._client}",
            f"Items: {self._items}",
            f"Discount: {self._discount * 100:.0f}%",
            f"Total after discount: {self.calculate_total():.2f} without taxes"
        ]
        return "\n".join(summary)
