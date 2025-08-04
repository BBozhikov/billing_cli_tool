
class TotalsCalculator:
    """
    Provides methods to calculate .
    """

    @staticmethod
    def calculate_subtotal(items) -> float:
        return sum(item.get("price", 0.0) for item in items)

    @staticmethod
    def applydiscount(amount: float, discount_rate) -> float:
        return amount * (1 - discount_rate)



    def calculate_total(, items, discount_rate) -> float:
        #@TODO
        pass
