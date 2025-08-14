import sqlite3
from datetime import datetime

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

def insert_into_database(insert_statement, *values):
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        cursor.execute(insert_statement, values)
        conn.commit()

def add_client(client_name, client_type):

    insert_statement = 'INSERT INTO clients(name,discount_type) VALUES(?,?)'
    insert_into_database(insert_statement, client_name, client_type)

def get_client(name):

    select_statement = 'SELECT * FROM clients WHERE name=?'
    client = get_one_from_database(select_statement, name)
    return client

def get_client_by_id(client_id):

    select_statement = 'SELECT * FROM clients WHERE id=?'
    client = get_one_from_database(select_statement, client_id)
    return client

def add_item(name, price):

    insert_statement = 'INSERT INTO item(name, price) VALUES(?,?)'
    insert_into_database(insert_statement, name, price)

def get_item(item_name):

    select_statement = 'SELECT * FROM items WHERE name=?'
    item = get_one_from_database(select_statement, item_name)
    return item

def get_invoice_by_id(invoice_id):

    select_statement = 'SELECT * FROM invoices WHERE id=?'
    invoice = get_one_from_database(select_statement, invoice_id)
    return invoice

def get_invoice_items_by_id(invoice_id):

    select_statement = 'SELECT * FROM invoice_items WHERE invoice_id=?'
    invoice_items = get_all_from_database(select_statement, invoice_id)
    return invoice_items

def create_new_invoice(name):

    insert_statement = 'INSERT INTO invoices(user_id, date) VALUES(?,?)'
    with sqlite3.connect(DATABASE) as connection:
        cursor = connection.cursor()
        client_id = get_client(name)
        cursor.execute(insert_statement, (client_id[0], datetime.now()))
        connection.commit()
        return cursor.lastrowid

def add_to_invoice(item_name, invoice_id):

    insert_statement = 'INSERT INTO invoice_items(invoice_id, item_id) VALUES(?,?)'
    item = get_item(item_name)
    item_id =item[0]
    insert_into_database(insert_statement, invoice_id, item_id)

def purchase_item(invoice_id, item_name, quantity):

    item = get_item(item_name)
    if not item:
        raise ValueError(f"Item '{item_name}' not found in database.")
    item_id = item[0]

    invoice = get_invoice_by_id(invoice_id)
    if not invoice:
        raise ValueError(f"Invoice ID {invoice_id} not found.")

    insert_statement = 'INSERT INTO invoice_items(invoice_id, item_id,quantity) VALUES(?,?,?)'
    insert_into_database(insert_statement, invoice_id, item_id, quantity)


def get_all_items_from_bill(invoice_id):

    insert_statement = (
        'SELECT items.name, items.price, invoice_items.quantity FROM items\
        JOIN invoice_items ON items.id = invoice_items.item_id \
        WHERE invoice_items.invoice_id = ?'
    )
    items_list = get_all_from_database(insert_statement, invoice_id)
    items_dicts = []
    for name, price, qty in items_list:
        items_dicts.append({
            "name": name,
            "price": price,
            "quantity": qty
        })
    return items_dicts
