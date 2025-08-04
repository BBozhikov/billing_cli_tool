"""
Module: discount.py
"""

from typing import List, Dict


class DiscountService:

    @staticmethod
    def calculate_discounted_total(items, discount_rate):
        if not 0.0 <= discount_rate <= 1.0:
            raise ValueError("Discount rate must be between 0.0 and 1.0.")

        total = sum(item.get("price", 0.0) for item in items)
        return total * (1 - discount_rate)

    @staticmethod
    def display(items):
        print("Item Summary:")
        for idx, item in enumerate(items, 1):
            name = item.get("name", "Unknown")
            price = item.get("price", 0.0)
            print(f"  {idx}. {name} - ${price:.2f}")
