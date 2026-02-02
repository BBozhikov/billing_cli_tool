import sqlite3
from datetime import datetime

DATABASE = 'db/billing.db'


class DatabaseIO():
    
    @staticmethod
    def get_all_from_database(select_statement, *values):
        with sqlite3.connect(DATABASE) as conn:
            cursor = conn.cursor()
            cursor.execute(select_statement, values)
            value = cursor.fetchall()
        return value

    @staticmethod
    def get_one_from_database(select_statement, *values):
        with sqlite3.connect(DATABASE) as conn:
            cursor = conn.cursor()
            cursor.execute(select_statement, values)
            value = cursor.fetchone()
        return value

    @staticmethod
    def insert_into_database(insert_statement, *values):
        with sqlite3.connect(DATABASE) as conn:
            cursor = conn.cursor()
            cursor.execute(insert_statement, values)
            conn.commit()

    @staticmethod
    def add_client(client_name, client_type):

        insert_statement = 'INSERT INTO clients(name,discount_type) VALUES(?,?)'
        DatabaseIO.insert_into_database(insert_statement, client_name, client_type)

    @staticmethod
    def get_client(name):

        select_statement = 'SELECT * FROM clients WHERE name=?'
        client = DatabaseIO.get_one_from_database(select_statement, name)
        return client

    @staticmethod
    def get_client_by_id(client_id):

        select_statement = 'SELECT * FROM clients WHERE id=?'
        client = DatabaseIO.get_one_from_database(select_statement, client_id)
        return client
    
    @staticmethod
    def get_all_clients():

        select_statement = "SELECT name FROM clients"
        clients = DatabaseIO.get_all_from_database(select_statement)
        client_list = [client for (client,) in clients]
        return client_list

    @staticmethod
    def add_item(name: str, price):

        insert_statement = 'INSERT INTO items(name, price) VALUES(?,?)'
        DatabaseIO.insert_into_database(insert_statement, name.title(), price)

    @staticmethod
    def get_item(item_name):

        select_statement = 'SELECT * FROM items WHERE name=?'
        item = DatabaseIO.get_one_from_database(select_statement, item_name)
        return item

    @staticmethod
    def get_invoice_by_id(invoice_id):

        select_statement = 'SELECT * FROM invoices WHERE id=?'
        invoice = DatabaseIO.get_one_from_database(select_statement, invoice_id)
        return invoice

    @staticmethod
    def create_new_invoice(name):

        insert_statement = 'INSERT INTO invoices(user_id, date) VALUES(?,?)'
        with sqlite3.connect(DATABASE) as connection:
            cursor = connection.cursor()
            client_id = DatabaseIO.get_client(name)
            cursor.execute(insert_statement, (client_id[0], datetime.now()))
            connection.commit()
            return cursor.lastrowid

    @staticmethod
    def purchase_item(invoice_id, item_name, quantity):

        item = DatabaseIO.get_item(item_name)
        if not item:
            raise ValueError(f"Item '{item_name}' not found in database.")
        item_id = item[0]

        invoice = DatabaseIO.get_invoice_by_id(invoice_id)
        if not invoice:
            raise ValueError(f"Invoice ID {invoice_id} not found.")

        insert_statement = 'INSERT INTO invoice_items(invoice_id, item_id,quantity) VALUES(?,?,?)'
        DatabaseIO.insert_into_database(insert_statement, invoice_id, item_id, quantity)


    @staticmethod
    def get_all_items_from_bill(invoice_id):

        insert_statement = (
            'SELECT items.name, items.price, invoice_items.quantity FROM items\
            JOIN invoice_items ON items.id = invoice_items.item_id \
            WHERE invoice_items.invoice_id = ?'
        )
        items_list = DatabaseIO.get_all_from_database(insert_statement, invoice_id)
        items_dicts = []
        for name, price, qty in items_list:
            items_dicts.append({
                "name": name,
                "price": price,
                "quantity": qty
            })
        return items_dicts
    
    @staticmethod
    def get_all_items_available():

        select_statement = "SELECT name FROM items"
        items = DatabaseIO.get_all_from_database(select_statement)
        items_list = [item for (item,) in items]
        return items_list

    @staticmethod
    def get_all_discount_types():

        select_statement = "SELECT type FROM discounts"
        discounts = DatabaseIO.get_all_from_database(select_statement)
        discount_list = [discount for (discount,) in discounts]
        return discount_list
    
    @staticmethod
    def get_discounts_information():
        select_statement = "SELECT type, percentage FROM discounts"
        result = DatabaseIO.get_all_from_database(select_statement)
        client_discount = {row[0]: row[1]/100 for row in result}

        return client_discount
    
    @staticmethod
    def insert_discount_into_database(client_type, percentage):
        insert_statement = "INSERT INTO discounts(type, percentage) VALUES(?,?)"
        DatabaseIO.insert_into_database(insert_statement, client_type, percentage)
