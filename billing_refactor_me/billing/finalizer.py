

from typing import List, Dict

# Constants
VALID_STATUS = "VALID"
CANCELLED_STATUS = "CANCELLED"


class InvoiceFinalizer:

    def __init__(self, items: List[Dict[str, float]]):
        self._items = items
        self._status = VALID_STATUS

    def calculate_total(self) -> float:
        return sum(item.get("amount", 0.0) for item in self._items)

    def cancel_invoice(self):
        self._status = CANCELLED_STATUS

    @property
    def status(self) -> str:
        return self._status
