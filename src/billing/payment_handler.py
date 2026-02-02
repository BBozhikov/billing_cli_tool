"""
Module for handling and tracking payments toward a required total amount.

Provides functionality to apply payments, check remaining balance,
and determine if the total has been fully paid.
"""

from typing import Final

# Constants
ZERO: Final[float] = 0.0


class PaymentHandler:
    """
    Handles tracking of payments toward a specified total amount.

    Allows incremental payments, balance checking, and status reporting.
    """


    def __init__(self, amount_needed: float):
        """
        Initializes a new payment handler with the required amount.

        Args:
            amount_needed (float): The total amount due. Must be non-negative.

        Raises:
            ValueError: If the required amount is negative.
        """

        if amount_needed < ZERO:
            raise ValueError("Total due must be non-negative.")
        self._amount_needed = amount_needed
        self._amount_paid = ZERO

    def make_payment(self, amount) -> str:
        """
        Applies a payment toward the total due and returns the payment status.

        Args:
            amount (float): The payment amount. Must be positive.

        Returns:
            str: "Payment completed" if the total is met or exceeded,
                 "Partial payment received" otherwise.

        Raises:
            ValueError: If the payment amount is not positive.
        """

        if amount <= ZERO:
            raise ValueError("Payment amount must be positive.")

        self._amount_paid += amount

        if self._amount_paid >= self._amount_needed:
            return "Payment completed"
        return "Partial payment received"

    def reset_payment(self) -> None:
        """Resets the paid amount back to zero."""
        self._amount_paid = ZERO

    @property
    def amount_paid(self) -> float:
        """
        Returns the total amount paid so far.

        Returns:
            float: The accumulated payments.
        """
        return self._amount_paid

    @property
    def remaining_balance(self) -> float:
        """
        Calculates the remaining unpaid amount.

        Returns:
            float: The outstanding balance, or 0.0 if fully paid.
        """
        return max(self._amount_needed - self._amount_paid, ZERO)
