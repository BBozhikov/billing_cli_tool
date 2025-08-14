import sqlite3
from billing_refactor_me.client.input_collector import InputCollector

DATABASE = 'db/billing.db'

def get_all_from_database(select_statement, *values):
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        cursor.execute(select_statement, values)
        value = cursor.fetchall()
    return value

def get_one_from_database(select_statement, *values):
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        cursor.execute(select_statement, values)
        value = cursor.fetchone()
    return value

def add_client(client_name, client_type):

    insert_statement = 'INSERT INTO clients(name,discount_type) VALUES(?,?)'
    with sqlite3.connect(DATABASE) as conn:

        cursor = conn.cursor()
        cursor.execute(insert_statement, (client_name, client_type,))
        conn.commit()

def get_clients():

    select_statement = 'SELECT * FROM client'
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        cursor.execute(select_statement)
        clients = cursor.fetchall()
    return clients

def add_discount():

    discount_type = InputCollector.get_discount_type()
    discount_amount = InputCollector.collect_discount_amount()
    insert_statement = 'INSERT INTO discounts(type,percentage) VALUES(?,?)'
    with sqlite3.connect(DATABASE) as conn:

        cursor = conn.cursor()
        cursor.execute(insert_statement, (discount_type, discount_amount,))
        conn.commit()

def add_items():

    items = InputCollector.get_items()
    insert_statement = 'INSERT INTO item(description, price) VALUES(?,?)'
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        cursor.executemany(insert_statement, items)
        conn.commit()

def get_item(item_description):

    select_statement = 'SELECT * FROM item WHERE description=?'
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        cursor.execute(select_statement, (item_description,))
        item = cursor.fetchone()
    return item

def get_invoice_by_id(invoice_id):

    select_statement = 'SELECT * FROM invoices WHERE id=?'
    invoice = get_one_from_database(select_statement, invoice_id)
    return invoice

def get_invoice_items_by_id(invoice_id):
    select_statement = 'SELECT * FROM invoice_items WHERE invoice_id=?'
    invoice_items = get_all_from_database(select_statement, invoice_id)
    return invoice_items

def get_client_by_id(client_id):
    select_statement = 'SELECT * FROM clients WHERE id=?'
    client = get_one_from_database(select_statement, client_id)
    return client

def get_item_by_id(item_id):
    select_statement = 'SELECT * FROM items WHERE id=?'
    item = get_one_from_database(select_statement, item_id)
    return item

def get_info_for_invoice(invoice_id):
    select_statement = 'SELECT clients.name, SUM(invoice_items.quantity), \
                        SUM(items.price*invoice_items.quantity), discounts.percentage, \
                        SUM(items.price*invoice_items.quantity)*((100-discounts.percentage)/100) \
                        FROM clients JOIN invoices on clients.id = invoices.user_id \
                        JOIN invoice_items on invoices.id = invoice_items.invoice_id \
                        JOIN items on invoice_items.item_id = items.id \
                        JOIN discounts on discounts.type = clients.discount_type WHERE invoices.id=?'
    info = get_one_from_database(select_statement, invoice_id)
    return info
    