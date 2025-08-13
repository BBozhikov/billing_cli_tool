from datetime import datetime
from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Table

Base = declarative_base()


class Discounts(Base):

    __tablename__ = "discounts"

    type = Column(String, primary_key=True)
    percentage = Column(Float, nullable=False)

class Client(Base):
    __tablename__ = "clients"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    discount_type = Column(String, ForeignKey("discounts.type"))

    discount = relationship("Discounts")
    invoices = relationship("Invoice", back_populates="client")

class Items(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False, unique=True)
    price = Column(Float, nullable=False)

class Invoice(Base):
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("clients.id"))
    date = Column(DateTime, default=datetime.now)

    client = relationship("Client", back_populates="invoices")
    items = relationship("Items", secondary="invoice_items")

invoice_items = Table(
    "invoice_items",
    Base.metadata,
    Column("invoice_id", ForeignKey("invoices.id"), primary_key=True),
    Column("item_id", ForeignKey("items.id"), primary_key=True),
    Column("quantity", Integer, default=1)
)
