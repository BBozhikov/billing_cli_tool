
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
    def collect_client_name():
        name = input("Enter client name: ").strip()
        return name or "Unknown"

    @staticmethod
    def collect_items_count():
        count = 0
        try:
            count = int(input("Enter number of items: "))
            return count
        except ValueError:
            print(WARN_INVALID_COUNT)
            return 0

    @staticmethod
    def collect_items() -> List[Dict[str, float]]:
        count = InputCollector.collect_items_count()

        items = []
        for i in range(count):
            temp_dict = {"description":"","price":0.00}
            try:
                description = input(f"Enter description for item #{i + 1}: ")
                temp_dict["description"] = description
                price = float(input(f"Enter price for item #{i + 1}: "))
                temp_dict["price"] = price
                items.append(temp_dict)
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
