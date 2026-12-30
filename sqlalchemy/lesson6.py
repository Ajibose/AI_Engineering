from sqlalchemy import (
    Column, Integer, MetaData, Numeric, Table, Text,
    create_engine, insert, select, text, update,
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

orders = Table(
    "orders",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("product_id", Integer, nullable=False),
    Column("quantity", Integer, nullable=False),
    Column("customer_phone", Text, nullable=False),
)

with engine.begin() as conn:
    conn.execute(text("TRUNCATE orders, products RESTART IDENTITY"))
    conn.execute(insert(products), [
        {"name": "Oraimo 20000mAh power bank", "price_naira": 18750, "stock": 37},
        {"name": "USB-C cable 1m", "price_naira": 2300, "stock": 112},
        {"name": "Tecno phone case", "price_naira": 3500, "stock": 0},
    ])

with engine.begin() as conn:
    conn.execute(
        update(products)
        .where(products.c.id == 1)
        .values(stock=products.c.stocks - 1)
    )

    order_id = conn.execute(
        insert(orders)
        .values(product_id=1, quantity=1, customer_phone="08031234567")
        .returning(orders.c.id)
    ).scalar_one()

with engine.connect() as conn:
    for row in conn.execute(select(products.c.name, products.c.stock).order_by(products.c.id)):
        print(row.name, row.stock)