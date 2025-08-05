"""
@TODO.
"""


class TotalsCalculator:

    def __init__(self, tax_rate: float = 0.2):
        if not 0.0 <= tax_rate <= 1.0:
            raise ValueError("Tax rate must be between 0.0 and 1.0.")
        self._tax_rate = tax_rate

    def calculate_gross_total(self, items):
        gross_total = 0.0

        for _, i in items:
            if i < 0:
                raise ValueError("Item price cannot be negative.")
            gross_total += i
        
        return gross_total
    
    def calculate_net_total(self, gross_total):

        tax = gross_total * self._tax_rate
        net_total = gross_total - tax
        return net_total

