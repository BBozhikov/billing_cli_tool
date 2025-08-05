

from typing import List, Dict

# Constants
VALID_STATUS = "VALID"
CANCELLED_STATUS = "CANCELLED"


class InvoiceFinalizer:


    def __init__(self):
        self._status = VALID_STATUS

    @property
    def status(self) -> str:
        return self._status
    
    @status.setter
    def status(self, value):
        self._status = value

    def cancel_invoice(self):
        self.status = CANCELLED_STATUS

