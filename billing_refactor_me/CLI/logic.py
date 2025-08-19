"""
Business logic layer for billing operations.

Includes functions to manage clients, discounts, invoices, and items,
as well as to generate invoice reports.
"""
from billing_refactor_me.billing.invoice_manager import InvoiceManager
from billing_refactor_me.db_io import DatabaseIO
from billing_refactor_me.client.report_writer import write_invoice_report

def add_discount(client_type, discount_amount):
    """
    Adds or updates a discount for a given client type.

    Args:
        client_type (str): The client category (e.g., "VIP", "LOYAL").
        discount_amount (float): Discount rate as a decimal (e.g., 0.1 for 10%).
    """
    InvoiceManager.discount_service.add_discount(client_type, discount_amount)

def add_client(client_name, client_type):
    """
    Adds a new client to the database.

    Args:
        client_name (str): The name of the client.
        client_type (str): The type/category of the client.
    """
    DatabaseIO.add_client(client_name, client_type)

def billing_start(client_name, items):
    """
    Starts the billing process for a client and prints invoice summary.

    Args:
        client_name (str): The name of the client.
        items (List[dict]): A list of items with 'name' and 'quantity' keys.
    """
    invoice_manager = InvoiceManager(client_name)

    for item in items:
        DatabaseIO.purchase_item(invoice_manager.invoice_id, item["name"], item["quantity"])
    print(invoice_manager.generate_invoice_summary())

def invoice_report(invoice_id):
    """
    Generates a detailed invoice report and writes it to file.

    Args:
        invoice_id (int or str): The ID of the invoice to report on.
    """
    invoice = DatabaseIO.get_invoice_by_id(invoice_id)
    client_id = invoice[1]
    client = DatabaseIO.get_client_by_id(client_id)
    client_name = client[1]
    items = DatabaseIO.get_all_items_from_bill(invoice_id)
    client_type = client[2]
    invoice_manager = InvoiceManager(client_name)
    discount = invoice_manager.discount_service.get_discount(client_type)
    invoice_manager.invoice_id = invoice_id
    total = invoice_manager.calculate_total()
    write_invoice_report(client_name, items, discount, total)

def add_item(name, price):
    """
    Adds a new item to the database.

    Args:
        name (str): The name of the product.
        price (float): Price for a single unit of the item.
    """
    DatabaseIO.add_item(name, price)
