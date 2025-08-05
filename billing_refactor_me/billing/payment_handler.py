
from typing import Final

# Constants
ZERO: Final[float] = 0.0


class PaymentHandler:

    def __init__(self, amount_needed):
        if amount_needed < ZERO:
            raise ValueError("Total due must be non-negative.")
        self._amount_needed = amount_needed
        self._amount_paid = ZERO

    def make_payment(self, amount) -> str:
        if amount <= ZERO:
            raise ValueError("Payment amount must be positive.")

        self._amount_paid += amount

        if self._amount_paid >= self._amount_needed:
            return "Payment completed"
        return "Partial payment received"

    def reset_payment(self) -> None:
        self._amount_paid = ZERO

    @property
    def amount_paid(self) -> float:
        return self._amount_paid

    @property
    def remaining_balance(self) -> float:
        return max(self._amount_needed - self._amount_paid, ZERO)
