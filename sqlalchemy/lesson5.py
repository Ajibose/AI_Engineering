from sqlalchemy import (
    Column, Integer, MetaData, Numeric, Table, Text, create_engine, select, text,
)

engine = create_engine(
    "postgresql+psycopg://store:store_dev@localhost:5434/store",
    echo=True,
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

with engine.begin() as conn:
    conn.execute(text("TRUNCATE orders, products RESTART IDENTITY"))
    conn.execute(text("""
        INSERT INTO products (name, price_naira, stock) VALUES
        ('Oraimo 20000mAh power bank', 18750.00, 37),
        ('USB-C cable 1m', 2300.00, 112),
        ('Tecno phone case', 3500.00, 0)
    """))

query = select(products.c.name, products.c.stock).where(products.c.price_naira < 5000)
print(query)
print(products.c.price_naira < 5000)

with engine.connect() as conn:
    for row in conn.execute(query):
        print(row.name, row.stock)