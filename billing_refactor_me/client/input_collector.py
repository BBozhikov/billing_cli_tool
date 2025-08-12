"""
Handles user input collection and validation for client billing data.
"""
from typing import List, Dict, Final
from billing_refactor_me.client.client_info import Client

# Constants
ZERO: Final[float] = 0.0

# Constants
WARN_INVALID_COUNT = "[WARN] Invalid count. Defaulting to 0."
WARN_INVALID_PRICE = "[WARN] Invalid price. Skipping item."
WARN_INVALID_PAYMENT = "[WARN] Invalid payment. Defaulting to 0."

class InputCollector:
    """
    Collects and validates user input for clients, items, and discounts.
    """

    @staticmethod
    def collect_client_name():
        """Collects the client's name from input."""
        client_name = input("Enter client name: ").strip()
        return client_name or "Unknown"

    @staticmethod
    def collect_client_type():
        """Collects the client's type from input."""
        client_type = input("Enter client type: ").strip()
        return client_type or "DEFAULT"

    @staticmethod
    def get_client_info():
        """Returns a Client object with name and type."""
        client_name = InputCollector.collect_client_name()
        client_type = InputCollector.collect_client_type()
        client = Client(client_name, client_type)
        return client

    @staticmethod
    def collect_items_count():
        """Collects and validates the number of items."""
        item_count = 0
        try:
            item_count = int(input("Enter number of items: "))
            if item_count < ZERO:
                print(WARN_INVALID_COUNT)
                item_count = 0
        except ValueError:
            print(WARN_INVALID_COUNT)
            item_count = 0
        return item_count

    @staticmethod
    def collect_item_description(item_number: int):
        """Collects description for an item."""
        description = input(f"Enter description for item #{item_number}: ")
        return description

    @staticmethod
    def collect_item_price(item_number: int):
        """Collects price for an item."""
        price = float(input(f"Enter price for item #{item_number}: "))
        return price

    @staticmethod
    def get_item_info(item_index: int):
        """Returns item data (description and price) as a dict."""
        item = {"description":"","price":0.00}
        description = InputCollector.collect_item_description(item_index + 1)
        item["description"] = description
        price = InputCollector.collect_item_price(item_index + 1)
        item["price"] = price
        return item

    @staticmethod
    def is_item_price_valid(item_price: float):
        """Checks if the given price is a valid float ≥ 0."""
        is_price_valid =True
        if not isinstance(item_price, float) or item_price < ZERO:
            print(WARN_INVALID_PRICE)
            is_price_valid = False
        return is_price_valid

    @staticmethod
    def get_items() -> List[Dict[str, float]]:
        """Collects and validates a list of items."""
        item_count = InputCollector.collect_items_count()

        item_list = []
        for item_index in range(item_count):
            temp_item = InputCollector.get_item_info(item_index)
            if not InputCollector.is_item_price_valid(temp_item["price"]):
                continue
            item_list.append(temp_item)

        return item_list

    @staticmethod
    def collect_payment_amount():
        """Collects the amount client wants to pay from input."""
        try:
            pay_amount = float(input("How much would you like to pay: "))
            if pay_amount < 0:
                print(WARN_INVALID_PAYMENT)
                pay_amount = 0
        except ValueError:
            print(WARN_INVALID_PAYMENT)
            pay_amount = 0
        return pay_amount
