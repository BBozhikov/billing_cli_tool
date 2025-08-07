"""
PaymentHandler module to manage and track payments towards a specified amount.
"""

from typing import Final

# Constants
ZERO: Final[float] = 0.0


class PaymentHandler:
    """
    Tracks payments towards a target amount and indicates completion status.
    """


    def __init__(self, amount_needed: float):
        """
        Initialize with the total amount due.

        Args:
            amount_needed (float): Non-negative total amount required.

        Raises:
            ValueError: If amount_needed is negative.
        """

        if amount_needed < ZERO:
            raise ValueError("Total due must be non-negative.")
        self._amount_needed = amount_needed
        self._amount_paid = ZERO

    def make_payment(self, amount) -> str:
        """
        Add a payment and return payment status.

        Args:
            amount (float): Positive payment amount.

        Returns:
            str: "Payment completed" or "Partial payment received".

        Raises:
            ValueError: If amount is not positive.
        """

        if amount <= ZERO:
            raise ValueError("Payment amount must be positive.")

        self._amount_paid += amount

        if self._amount_paid >= self._amount_needed:
            return "Payment completed"
        return "Partial payment received"

    def reset_payment(self) -> None:
        """Reset the amount paid to zero"""
        self._amount_paid = ZERO

    @property
    def amount_paid(self) -> float:
        """Total amount paid for now"""
        return self._amount_paid

    @property
    def remaining_balance(self) -> float:
        """How much is left to be paid"""
        return max(self._amount_needed - self._amount_paid, ZERO)
