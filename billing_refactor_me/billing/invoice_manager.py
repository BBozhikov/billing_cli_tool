


from typing import List, Dict

# Constants
MIN_DISCOUNT = 0.0
MAX_DISCOUNT = 1.0


class InvoiceManager:

    def __init__(self, client_name: str, items: List[Dict[str, float]]):
        self._client_name = client_name
        self._items = items
        self._discount = 0.0

    @property
    def items(self) -> List[Dict[str, float]]:
        return self._items.copy()

    def calculate_total(self):
        subtotal = sum(item.get('price', 0.0) for item in self._items)
        return subtotal * (1 - self._discount)

    def apply_discount(self, discount) -> None:
        if not MIN_DISCOUNT <= discount <= MAX_DISCOUNT:
            raise ValueError("Discount must be between 0.0 and 1.0")
        self._discount = discount

    def generate_invoice_summary(self):
        summary = [
            f"Client: {self._client_name}",
            f"Items: {self._items}",
            f"Discount: {self._discount * 100:.0f}%",
            f"Total after discount: {self.calculate_total():.2f}"
        ]
        return "\n".join(summary)



