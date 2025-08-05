from typing import Dict


class DiscountService:

    def __init__(self, default_discount: float):
        self._initial_default = default_discount
        self._default_discount = default_discount
        self._client_discounts: Dict[str, float] = {
            "VIP": 0.2,
            "LOYAL": 0.1,
            "DEFAULT": default_discount
        }

    def get_discount(self, client_type) -> float:
        return self._client_discounts.get(client_type, self._default_discount)

    def add_discount(self, client_type: str, discount: float) -> None:
        if not 0.0 <= discount <= 1.0:
            raise ValueError("Discount must be between 0.0 and 1.0")
        self._client_discounts[client_type] = discount

    def reset_discounts(self) -> None:
        """
        Resets all client-specific discounts and restores the default.
        """
        self._client_discounts.clear()
        self._default_discount = self._initial_default
