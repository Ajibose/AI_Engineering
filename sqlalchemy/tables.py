import os

from dotenv import load_dotenv
from sqlalchemy import Column, Integer, MetaData, Numeric, Table, Text, create_engine

load_dotenv()

DATABASE_URL = os.environ["DATABASE_URL"]
engine = create_engine(
    "postgresql+psycopg://store:store_dev@localhost:5434/store",
    echo=False,
)
metadata = MetaData()

products = Table(
    "products",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("name", Text, nullable=False),
    Column("price_naira", Numeric(10, 2), nullable=False),
    Column("stock", Integer, nullable=False),
)

orders = Table(
    "orders",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("product_id", Integer, nullable=False),
    Column("quantity", Integer, nullable=False),
    Column("customer_phone", Text, nullable=False),
)