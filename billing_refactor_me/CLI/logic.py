from billing_refactor_me.billing.invoice_manager import InvoiceManager
from billing_refactor_me import db_io

def add_discount(client_type, discount_amount):
    InvoiceManager.discount_service.add_discount(client_type, discount_amount)

def add_client(client_name, client_type):
    db_io.add_client(client_name, client_type)

def billing_start(client_name):

    invoice_manager = InvoiceManager(client_name)
    invoice_manager.invoice_id = 1
    print(invoice_manager.calculate_total())

def purchase():
    pass

def invoice_report():
    pass
