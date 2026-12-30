from sqlalchemy import insert, select, text
from tables import engine, products, orders

with engine.begin() as conn:
    conn.execute(text("TRUNCATE orders, products RESTART IDENTITY"))
    conn.execute(insert(products), [
        {"name": "Oraimo 20000mAh power bank", "price_naira": 18750, "stock": 37},
        {"name": "USB-C cable 1m", "price_naira": 2300, "stock": 112},
        {"name": "Tecno phone case", "price_naira": 3500, "stock": 0},
    ])
    conn.execute(insert(orders), [
        {"product_id": 1, "quantity": 1, "customer_phone": "08031234567"},
        {"product_id": 2, "quantity": 3, "customer_phone": "07065550192"},
        {"product_id": 1, "quantity": 1, "customer_phone": "09021187463"},
    ])

query = (
    select(orders.c.id, products.c.name, orders.c.quantity, orders.c.customer_phone)
    .select_from(orders)
    .join(products, orders.c.product_id == products.c.id)
    .order_by(orders.c.id)
)

print(query)

with engine.connect() as conn:
    for row in conn.execute(query):
        print(row.id, row.name, row.quantity, row.customer_phone)