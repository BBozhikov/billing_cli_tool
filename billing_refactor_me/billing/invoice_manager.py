


from typing import List, Dict
from billing_refactor_me.client.client import Client
from billing_refactor_me.billing.finalizer import InvoiceFinalizer
from billing_refactor_me.billing.totals import TotalsCalculator
from billing_refactor_me.billing.discount_service import DiscountService

DEFAULT_DISCOUNT: float = 0.05


class InvoiceManager(InvoiceFinalizer):


    def __init__(self, client: Client, items: List[Dict[str, float]], tax_rate: float = 0.2):
        self._client = client
        self._items = items
        super().__init__()
        self._total_calc = TotalsCalculator(tax_rate)
        self.discount_service = DiscountService(DEFAULT_DISCOUNT)
        self._discount = DEFAULT_DISCOUNT

    @property
    def items(self) -> List[Dict[str, float]]:
        return self._items.copy()
    
    @property
    def discount(self):
        return self._discount
    
    @discount.setter
    def discount(self, value):
        self._discount = value

    def calculate_total(self):
        subtotal = self._total_calc.calculate_gross_total(self.items)
        subtotal_after_discount = subtotal * (1 - self.discount)
        return self._total_calc.calculate_net_total(subtotal_after_discount)

    def apply_discount(self) -> None:
        new_discount = self.discount_service.get_discount(self._client.client_type)

        self._discount = new_discount

    def generate_invoice_summary(self):
        summary = [
            f"Client: {self._client.name}",
            f"Items: {self._items}",
            f"Discount: {self._discount * 100:.0f}%",
            f"Total after discount: {self.calculate_total():.2f}"
        ]
        return "\n".join(summary)



