
from typing import List, Dict

# Constants
WARN_INVALID_COUNT = "[WARN] Invalid count. Defaulting to 0."
WARN_INVALID_PRICE = "[WARN] Invalid price. Skipping item."
WARN_INVALID_DISCOUNT = "[WARN] Invalid discount. Defaulting to 0."


class InputCollector:
    """
    Collects input
    """

    @staticmethod
    def collect():
        name = input("Enter client name: ").strip()
        return name or "Unknown"

    @staticmethod
    def collect_items() -> List[Dict[str, float]]:
        try:
            count = int(input("Enter number of items: "))
        except ValueError:
            print(WARN_INVALID_COUNT)
            return []

        items = []
        for i in range(count):
            try:
                price = float(input(f"Enter price for item #{i + 1}: "))
                items.append({"price": price})
            except ValueError:
                print(WARN_INVALID_PRICE)

        return items

    @staticmethod
    def collect_discount():
        try:
            discount = float(input("Enter discount (0-1): "))
            return discount if 0.0 <= discount <= 1.0 else 0.0
        except ValueError:
            print(WARN_INVALID_DISCOUNT)
            return 0.0
