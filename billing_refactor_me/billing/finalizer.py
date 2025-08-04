

from typing import List, Dict

# Constants
VALID_STATUS = "VALID"
CANCELLED_STATUS = "CANCELLED"
DEFAULT_TOTAL = 0.0


class InvoiceFinalizer:


    def __init__(self, items: List[Dict[str, float]]):
        self._items = items
        self._status = VALID_STATUS

    @property
    def status(self) -> str:
        return self._status
    
    @status.setter
    def status(self, value):
        self._status = value

    def calculate_total(self) -> float:
        return sum(item.get("amount", DEFAULT_TOTAL) for item in self._items)

    def cancel_invoice(self):
        self.status = CANCELLED_STATUS

