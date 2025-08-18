from billing_refactor_me.billing.invoice_manager import InvoiceManager
from billing_refactor_me.db_io import DatabaseIO
from billing_refactor_me.client.report_writer import write_invoice_report

def add_discount(client_type, discount_amount):
    InvoiceManager.discount_service.add_discount(client_type, discount_amount)

def add_client(client_name, client_type):
    DatabaseIO.add_client(client_name, client_type)

def billing_start(client_name, items_str):

    invoice_manager = InvoiceManager(client_name)
    items = parse_items(items_str)

    for item in items:
        DatabaseIO.purchase_item(invoice_manager.invoice_id, item["name"], item["quantity"])
    print(invoice_manager.generate_invoice_summary())

def invoice_report(invoice_id):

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
    DatabaseIO.add_item(name, price)

def parse_items(items_str):
    items = []
    for entry in items_str.split(","):
        name, qty = entry.split(":")
        items.append({"name": name.strip(), "quantity": int(qty)})
    return items
