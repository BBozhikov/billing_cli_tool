from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Discounts, Client, Items, Invoice, invoice_items
from datetime import datetime

# Connect to the existing DB
engine = create_engine("sqlite:///db/billing.db")
Session = sessionmaker(bind=engine)
session = Session()

# --- Add discounts ---
# discount1 = Discounts(type="DEFAULT", percentage=5.0)
# discount2 = Discounts(type="VIP", percentage=20.0)
# session.add_all([discount1])
# session.commit()

# # --- Add clients ---
# client1 = Client(name="Alice")
# client2 = Client(name="Bob", discount_type="VIP")
# session.add_all([client1, client2])
# session.commit()

# # --- Add items ---
# item1 = Items(name="Laptop", price=1000)
# item2 = Items(name="Mouse", price=50)
# item3 = Items(name="Keyboard", price=80)
# session.add_all([item1, item2, item3])
# session.commit()

# # --- Create invoices ---
# invoice1 = Invoice(client=client1, date=datetime.now())
# invoice2 = Invoice(client=client2, date=datetime.now())
# session.add_all([invoice1, invoice2])
# session.commit()

# # --- Link items to invoices ---
# # Note: Use the association table directly if you need quantities
# conn = engine.connect()
# conn.execute(invoice_items.insert(), [
#     {"invoice_id": invoice1.id, "item_id": item1.id, "quantity": 1},
#     {"invoice_id": invoice1.id, "item_id": item2.id, "quantity": 2},
#     {"invoice_id": invoice2.id, "item_id": item2.id, "quantity": 1},
#     {"invoice_id": invoice2.id, "item_id": item3.id, "quantity": 1},
# ])
# conn.close()

# session.execute(invoice_items.insert(), [
#     {"invoice_id": 1, "item_id": 1, "quantity": 1},
#     {"invoice_id": 1, "item_id": 2, "quantity": 2},
#     {"invoice_id": 2, "item_id": 3, "quantity": 6},
# ])

# Commit session changes
session.commit()
session.close()

print("Database populated successfully!")
