import sqlite3
from datetime import datetime
from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker
from db.models import Items, invoice_items, Invoice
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

def get_client(name):

    select_statement = 'SELECT * FROM clients WHERE name=?'
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        cursor.execute(select_statement, (name,))
        client = cursor.fetchone()
    return client

def add_items():

    items = InputCollector.get_items()
    insert_statement = 'INSERT INTO item(description, price) VALUES(?,?)'
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        cursor.executemany(insert_statement, items)
        conn.commit()

def get_item(item_name):

    select_statement = 'SELECT * FROM item WHERE name=?'
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        cursor.execute(select_statement, (item_name,))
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
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        fetched_item = get_item(item_name)
        cursor.execute(insert_statement, (invoice_id, fetched_item[0]))
        conn.commit()

def purchase_item(invoice_id, item_name, quantity):

    engine = create_engine("sqlite:///db/billing.db")
    Session = sessionmaker(bind=engine)
    session = Session()

    # 1. Get the item from DB
    item = session.query(Items).filter_by(name=item_name).first()
    if not item:
        raise ValueError(f"Item '{item_name}' not found in database.")

    # 2. Check that the invoice exists
    invoice = session.query(Invoice).get(invoice_id)
    if not invoice:
        raise ValueError(f"Invoice ID {invoice_id} not found.")

    # 3. Insert into invoice_items table
    stmt = invoice_items.insert().values(
        invoice_id=invoice_id,
        item_id=item.id,
        quantity=quantity
    )
    session.execute(stmt)
    session.commit()


def get_all_items_from_bill(bill_id):

    engine = create_engine("sqlite:///db/billing.db")
    Session = sessionmaker(bind=engine)
    session = Session()

    statement = (
        select(Items.name, Items.price, invoice_items.c.quantity)
        .join(invoice_items, Items.id == invoice_items.c.item_id)
        .where(invoice_items.c.invoice_id == bill_id)
    )
    items = []
    for name, price, qty in session.execute(statement):
        items.append({
            "name": name,
            "price": price,
            "quantity": qty
        })
    return items

