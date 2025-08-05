"""
Module for handling invoice finalization status.
Provides functionality to manage the state of an invoice
(e.g., valid or cancelled).
Made to be inherited by InvoiceManager class.
"""

# Constants
VALID_STATUS = "VALID"
CANCELLED_STATUS = "CANCELLED"


class InvoiceFinalizer:
    """
    Manages the status of an invoice, allowing it to be marked
    as valid or cancelled.
    """


    def __init__(self):
        """
        Initializes the invoice with a default status of VALID.
        """
        self._status = VALID_STATUS

    @property
    def status(self) -> str:
        """
        Returns the current status of the invoice.

        Returns:
            str: The status of the invoice ("VALID" or "CANCELLED").
        """
        return self._status

    @status.setter
    def status(self, value) -> None:
        """
        Returns the current status of the invoice.

        Returns:
            str: The status of the invoice ("VALID" or "CANCELLED").
        """
        self._status = value

    def cancel_invoice(self) -> None:
        """
        Cancels the invoice by setting its status to CANCELLED.
        """
        self.status = CANCELLED_STATUS
