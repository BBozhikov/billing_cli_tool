import argparse
from typing import List, Dict
from billing_refactor_me.db_io import DatabaseIO

def uppercase_type(discount_type: str) -> str:
    discount_type = str(discount_type)
    if len(discount_type) > 10: # in case a single number is the discount type
        raise argparse.ArgumentTypeError("Client type cant be longer than 10 characters")
    discount_type = discount_type.upper()
    return discount_type

def valid_discount_check(discount_type: str) -> str:
    discount_type = discount_type.upper()
    all_types = DatabaseIO.get_all_discount_types()

    if discount_type not in all_types:
        raise argparse.ArgumentTypeError("No such discount type in the database")
    return discount_type

def valid_name_check(name: str) -> str:
    clients_list = DatabaseIO.get_all_clients()
    if name not in clients_list:
        raise argparse.ArgumentTypeError("The client is not in the database")
    return name

def valid_price(value: str) -> float:
    try:
        price = float(value)
    except ValueError:
        raise argparse.ArgumentTypeError("Invalid price. Must be a number.")

    if price <= 0:
        raise argparse.ArgumentTypeError("The price should be greater than 0.")
    return price

def valid_percantage_range(value: str) -> float:
    try:
        discount_percentage = float(value)
    except ValueError:
        raise argparse.ArgumentTypeError("Invalid percentage. Must be a number.")
    
    if 0 <= discount_percentage <= 100:
        return discount_percentage
    raise argparse.ArgumentTypeError("Must be a number between 0 and 100")



def parse_items(items_str: str) -> list[dict[str, int]]:
    """
    Parse raw items string into a list of dicts with keys 'name' and 'quantity'.
    Format: "mouse:2, keyboard:3"
    """
    items = []
    for entry in items_str.split(","):
        if ":" not in entry:
            raise ValueError(f"Invalid format '{entry}', expected name:quantity")

        name, qty_str = entry.split(":", 1)
        name = name.strip()
        name = name.title()
        if not name:
            raise ValueError("Item name cannot be empty")

        try:
            qty = int(qty_str)
        except ValueError:
            raise ValueError(f"Quantity for '{name}' must be an integer")

        items.append({"name": name, "quantity": qty})
    return items

def validate_item_name(items):

    all_items_list = DatabaseIO.get_all_items_available()

    for item in items:
        if item["name"] not in all_items_list:
            raise argparse.ArgumentTypeError(f"{item["name"]} is not currently available in our store")

def validate_item_quantity(items):
    
    for item in items:
        if item["quantity"] <= 0:
            raise argparse.ArgumentTypeError(f"Quantity for {item["name"]} must be greater than 0")

def validate_item(items_str: str):
    try:
        items = parse_items(items_str)
    except ValueError as e:
        raise argparse.ArgumentTypeError(str(e))
    
    validate_item_quantity(items)
    validate_item_name(items)

    return items
