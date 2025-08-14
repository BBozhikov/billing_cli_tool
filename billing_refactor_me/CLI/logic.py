from billing_refactor_me.billing.invoice_manager import InvoiceManager
from billing_refactor_me import db_io
from billing_refactor_me.client.report_writer import write_invoice_report
from billing_refactor_me.billing.discount_service import DiscountService


def add_discount(client_type, discount_amount):
    InvoiceManager.discount_service.add_discount(client_type, discount_amount)

def add_client(client_name, client_type):
    db_io.add_client(client_name, client_type)

def bill():
    pass

def invoice_report(invoice_id):
    report_info = db_io.get_info_for_invoice(invoice_id)
    client_name,_,_,discount,final_price = report_info
    write_invoice_report(client_name, _, discount, final_price)
