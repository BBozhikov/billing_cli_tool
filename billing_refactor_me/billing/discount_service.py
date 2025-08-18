"""
discount_service.py

Singleton class for managing client-based discount logic.
Handles default discounts and client-specific overrides.

# pylint: disable=attribute-defined-outside-init is used because they are defined in
the _init_instance but pylint doesn't like it, but that is the way for singleton
"""

from typing import Dict, Self
from sqlalchemy import create_engine, text
from billing_refactor_me.db_io import DatabaseIO


class DiscountService:
    """
    Singleton service that provides and manages discount rates
    for different client types.
    """
    _instance = None

    def __new__(cls, default_discount: float = 0.05) -> Self:
        """
        Creates or returns the singleton instance of DiscountService.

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
        Initializes the singleton instance with default and client discounts.

        Args:
            default_discount (float): The default discount to apply to clients
                without specific discounts - constant in invoice_manager.
        """
        self._initial_default = default_discount # pylint: disable=attribute-defined-outside-init
        self._default_discount = default_discount # pylint: disable=attribute-defined-outside-init

        # self._engine = create_engine("sqlite:///db/billing.db")

        # with self._engine.connect() as connection:
        #     result = connection.execute(text("SELECT type, percentage FROM discounts"))
        #     self._client_discounts = {row[0]: row[1]/100 for row in result}

        self._client_discounts = DatabaseIO.get_discounts_information()

        # self._client_discounts: Dict[str, float] = { # pylint: disable=attribute-defined-outside-init
        #     "VIP": 0.2,
        #     "LOYAL": 0.1,
        #     "DEFAULT": default_discount
        # }

    def get_discount(self, client_type: str = "DEFAULT") -> float:
        """
        Retrieves the discount rate for a given client type.

        Args:
            client_type (str): The type/category of the client [VIP, LOYAL and so on] usually 
            passed from the client instance.

        Returns:
            float: The discount rate for the client.
        """
        return self._client_discounts.get(client_type, self._default_discount)

    def add_discount(self, client_type: str, discount: float) -> None:
        """
        Adds or updates the discount rate for a specific client type.

        Args:
            client_type (str): The type/category of the client such as VIP or LOYAL
            discount (float): The discount rate (between 0.0 and 1.0).

        Raises:
            ValueError: If the discount is outside the valid range.
        """
        if not 0.0 <= discount <= 1.0:
            raise ValueError("Discount must be between 0.0 and 1.0")
        self._client_discounts[client_type] = discount
        # with self._engine.begin() as connection:
        #     connection.execute(
        #         text("INSERT INTO discounts(type, percentage) VALUES (:type, :percentage)"),
        #         {"type": client_type, "percentage": discount * 100} # injection vulnerability fix
        #     )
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
