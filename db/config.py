# from pathlib import Path
# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker, declarative_base

# DB_FILE = Path(__file__).resolve().parent / "billing.db"
# DB_URL = f"sqlite:///{DB_FILE.as_posix}"

# engine = create_engine(
#     DB_URL,
#     echo=False,
#     connect_args={"check_same_thread": False},
# )

# SessionLocal = sessionmaker(bind=engine, autoflush=False)
# Base = declarative_base()

# def init_db():
#     from db import models
#     Base.metadata.create_all(bind=engine)

# init_db()

from sqlalchemy import create_engine
from db.models import Base

engine = create_engine("sqlite:///db/billing.db")

Base.metadata.create_all(engine)

print("yesysysysysys")

# with engine.connect() as conn:
#     print("Connection successfull")