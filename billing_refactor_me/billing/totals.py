"""
Module for calculating gross and net totals, with tax handling.
"""
from typing import List


class TotalsCalculator:
    """
    Computes gross and net totals from item data using a configurable tax rate.
    """

    def __init__(self, tax_rate: float = 0.2):
        """
        Initializes the calculator with a tax rate.

        Args:
            tax_rate (float): Tax rate as a decimal between 0.0 and 1.0.

        Raises:
            ValueError: If tax_rate is not within the valid range.
        """

        if not 0.0 <= tax_rate <= 1.0:
            raise ValueError("Tax rate must be between 0.0 and 1.0.")
        self._tax_rate = tax_rate

    def calculate_gross_total(self, items: List) -> float:
        """
        Calculates the gross total from a list of items.

        Args:
            items (List[dict]): Each item must have 'price' (float or str) and 'quantity' (int).

        Returns:
            float: Total price before tax.
        """

        gross_total = 0.0

        item_totals: list[float] = [float(item["price"]) * item["quantity"] for item in items]
        # the casting is made because python considers that the value coming out of
        # the dict might be a str

        gross_total = sum(item_totals)
        return gross_total

    def calculate_net_total(self, gross_total: float) -> float:
        """
        Calculates the net total after subtracting tax from the gross total.

        Args:
            gross_total (float): Total before tax.

        Returns:
            float: Total after tax is deducted.
        """

        tax = gross_total * self._tax_rate
        net_total = gross_total - tax
        return net_total
