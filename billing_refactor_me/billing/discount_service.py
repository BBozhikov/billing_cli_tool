"""
discount_service.py
Provides a singleton `DiscountService` class for managing discount logic per client type.
This service handles default discounting as well as client-specific overrides,
persisting changes via the database layer. It retrieves initial data from the
database and provides functionality to update, reset, or query discounts.

# pylint: disable=attribute-defined-outside-init is used because they are defined in
the _init_instance but pylint doesn't like it, but that is the way for singleton
"""

from typing import Self
from billing_refactor_me.db_io import DatabaseIO


class DiscountService:
    """
    Singleton for managing discounts by client type.
    Supports default and client-specific rates with database persistence.
    """
    _instance = None

    def __new__(cls, default_discount: float = 0.05) -> Self:
        """
        Returns the singleton instance, creating it if needed.
        Args:
            default_discount (float): The default discount rate to apply
                if no client-specific discount is found.

        Returns:
            DiscountService: The singleton instance.
        """
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._init_instance(default_discount)
        return cls._instance

    def _init_instance(self, default_discount: float):
        """
        Initializes discounts and loads data from the database.

        Args:
            default_discount (float): The default discount to apply to clients
                without specific discounts - constant in invoice_manager.
        """
        self._initial_default = default_discount # pylint: disable=attribute-defined-outside-init
        self._default_discount = default_discount # pylint: disable=attribute-defined-outside-init

        self._client_discounts = DatabaseIO.get_discounts_information() # pylint: disable=attribute-defined-outside-init

    def get_discount(self, client_type: str = "DEFAULT") -> float:
        """
        Gets the discount for the given client type.

        Args:
            client_type (str): The type/category of the client [VIP, LOYAL and so on] usually 
            passed from the client instance.

        Returns:
            float: The discount rate for the client.
        """
        return self._client_discounts.get(client_type, self._default_discount)

    def add_discount(self, client_type: str, discount: float) -> None:
        """
        Adds or updates a discount for a client type.

        Args:
            client_type (str): The type/category of the client such as VIP or LOYAL
            discount (float): The discount rate (between 0.0 and 1.0).

        Raises:
            ValueError: If the discount is outside the valid range.
        """
        if not 0.0 <= discount <= 1.0:
            raise ValueError("Discount must be between 0.0 and 1.0")
        self._client_discounts[client_type] = discount
        DatabaseIO.insert_discount_into_database(client_type, discount * 100)

    def reset_discounts(self) -> None:
        """
        Resets all client-specific discounts and restores the initial default.
        """
        self._client_discounts.clear()
        self._default_discount = self._initial_default # pylint: disable=attribute-defined-outside-init

    @classmethod
    def _reset_singleton(cls):
        """Reset the singleton instance (for testing purposes only)."""
        cls._instance = None
