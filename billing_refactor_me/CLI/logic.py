from billing_refactor_me.billing.invoice_manager import InvoiceManager
from billing_refactor_me import db_io
from billing_refactor_me.client.report_writer import write_invoice_report
from billing_refactor_me.billing.discount_service import DiscountService


def add_discount(client_type, discount_amount):
    InvoiceManager.discount_service.add_discount(client_type, discount_amount)

def add_client(client_name, client_type):
    db_io.add_client(client_name, client_type)

def billing_start(client_name, items_str):

    invoice_manager = InvoiceManager(client_name)
    items = parse_items(items_str)

    for item in items:
        db_io.purchase_item(invoice_manager.invoice_id, item["name"], item["quantity"])
    print(invoice_manager.calculate_total())

def purchase():
    pass

def invoice_report(invoice_id):
    report_info = db_io.get_info_for_invoice(invoice_id)
    client_name,_,_,discount,final_price = report_info
    write_invoice_report(client_name, _, discount, final_price)


def parse_items(items_str):
    items = []
    for entry in items_str.split(","):
        name, qty = entry.split(":")
        items.append({"name": name.strip(), "quantity": int(qty)})
    return items