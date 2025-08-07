"""
TotalsCalculator module to compute gross and net totals with tax handling.
"""
from typing import List, Dict
from typing import cast


class TotalsCalculator:
    """
    Calculates gross and net totals from item prices and tax rate.
    """

    def __init__(self, tax_rate: float):
        """
        Initialize with a tax rate between 0.0 and 1.0.

        Args:
            tax_rate (float): Tax rate as a decimal fraction.

        Raises:
            ValueError: If tax_rate is outside the range [0.0, 1.0].
        """

        if not 0.0 <= tax_rate <= 1.0:
            raise ValueError("Tax rate must be between 0.0 and 1.0.")
        self._tax_rate = tax_rate

    def calculate_gross_total(self, items: List[Dict[str, str | float]]) -> float:
        """
        Calculate the gross total by summing item prices.

        Args:
            items (list of dict): Each item should have a 'price' key with float value.

        Returns:
            float: Sum of item prices.
        """

        gross_total = 0.0

        item_prices: list[float] = [cast(float, item["price"]) for item in items]
        # the casting is made because python considers that the value comming out of
        # the dict might be a str

        gross_total = sum(item_prices)
        return gross_total

    def calculate_net_total(self, gross_total: float) -> float:
        """
        Calculate the net total by subtracting tax from gross total.

        Args:
            gross_total (float): The gross amount before tax.

        Returns:
            float: Net total after applying tax.
        """

        tax = gross_total * self._tax_rate
        net_total = gross_total - tax
        return net_total
