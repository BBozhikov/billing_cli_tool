from billing_refactor_me.billing.discount_service import DiscountService
from billing_refactor_me.client.input_collector import InputCollector

from billing_refactor_me import db_io

def add_discount():
    db_io.add_discount()

def add_client(client_name, client_type):
    db_io.add_client(client_name, client_type)

def bill():
    pass

def invoice_report():
    pass
