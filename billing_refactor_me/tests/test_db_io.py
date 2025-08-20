import os
import unittest
import sqlite3
from unittest.mock import patch
from billing_refactor_me import db_io
from billing_refactor_me.db_io import DatabaseIO

class TestDatabaseIOIntegration(unittest.TestCase):
    

    @classmethod
    def setUpClass(cls):
        # point DatabaseIO to a dummy db file
        cls.DATABASE_PATH = "billing_refactor_me/tests/dummy/dummy_test.db"
        db_io.DATABASE = cls.DATABASE_PATH

        # atexit.register(lambda: os.path.exists(cls.DATABASE_PATH) and os.remove(cls.DATABASE_PATH))

        # create schema
        if not os.path.exists(cls.DATABASE_PATH):
            conn = sqlite3.connect(cls.DATABASE_PATH)
            cursor = conn.cursor()
            cursor.executescript("""
            CREATE TABLE clients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                discount_type TEXT NOT NULL
            );

            CREATE TABLE items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price REAL NOT NULL
            );

            CREATE TABLE invoices (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                date DATE
            );

            CREATE TABLE invoice_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                invoice_id INTEGER,
                item_id INTEGER,
                quantity INTEGER
            );

            CREATE TABLE discounts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                type TEXT NOT NULL,
                percentage REAL NOT NULL
            );
            """)
            conn.commit()
            conn.close()

    def setUp(self):
        # clear tables before each test
        conn = sqlite3.connect(self.DATABASE_PATH)
        cursor = conn.cursor()
        cursor.executescript("""
            DELETE FROM clients;
            DELETE FROM items;
            DELETE FROM invoices;
            DELETE FROM invoice_items;
            DELETE FROM discounts;
        """)
        conn.commit()
        conn.close()
    
    def test_add_client(self):
        DatabaseIO.add_client("Hello", "VIP")
        client = DatabaseIO.get_client("Hello")

        self.assertIsNotNone(client)

    def test_get_all_clients(self):
        DatabaseIO.add_client("Alice", "VIP")
        DatabaseIO.add_client("Victor", "DEFAULT")

        expected = ["Alice", "Victor"]

        result = DatabaseIO.get_all_clients()
        self.assertEqual(expected, result)

    def test_add_item(self):
        DatabaseIO.add_item("Keyboard", 200)
        expected = ["Keyboard"]

        real = DatabaseIO.get_all_items_available()
        self.assertEqual(expected, real)

    def test_get_item(self):
        DatabaseIO.add_item("Mouse", 40)
        expected = ("Mouse", 40.0)
        real = DatabaseIO.get_item("Mouse")

        self.assertEqual(expected, real[1:])

    def test_create_new_invoice(self):

        DatabaseIO.add_client("Alice", "VIP")

        result = DatabaseIO.create_new_invoice("Alice")

        self.assertIsNotNone(result)

    def test_purchase_item_when_item_does_not_exist(self):

        with self.assertRaises(ValueError):
            DatabaseIO.purchase_item(0, "plane", 3)

    def test_purchase_item_when_invoice_does_not_exist(self):

        DatabaseIO.add_item("Mouse", 50)

        with self.assertRaises(ValueError):
            DatabaseIO.purchase_item(1, "Mouse", 3)

    def test_purchase_item_good_arguments(self):

        DatabaseIO.add_item("Mouse", 50)
        DatabaseIO.add_client("Alice", "VIP")

        invoice_id = DatabaseIO.create_new_invoice("Alice")

        with patch("billing_refactor_me.db_io.DatabaseIO.insert_into_database") as mock_insert:

            DatabaseIO.purchase_item(invoice_id, "Mouse", 3)

            mock_insert.assert_called_once()

    def test_get_all_items_from_bill(self):

        DatabaseIO.add_item("Mouse", 50)
        DatabaseIO.add_client("Alice", "VIP")

        invoice_id = DatabaseIO.create_new_invoice("Alice")

        DatabaseIO.purchase_item(invoice_id, "Mouse", 3)

        expected = [{
            "name": "Mouse",
            "price": 50,
            "quantity": 3
        }]

        real = DatabaseIO.get_all_items_from_bill(invoice_id)

        self.assertEqual(expected, real)

    def test_get_all_discount_types(self):

        DatabaseIO.insert_discount_into_database("VIP", 20)
        DatabaseIO.insert_discount_into_database("DEFAULT", 5)

        expected = ["VIP", "DEFAULT"]
        real = DatabaseIO.get_all_discount_types()

        self.assertEqual(real, expected)

    def test_discount_information(self):

        DatabaseIO.insert_discount_into_database("VIP", 20)

        expected = {"VIP": 0.2}
        real = DatabaseIO.get_discounts_information()

        self.assertEqual(real, expected)






    # to delete the dummy database
        