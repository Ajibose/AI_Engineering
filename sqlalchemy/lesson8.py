from sqlalchemy import select
from tables import engine, orders, products

query = (
    select(products.c.name, orders.c.id.label("order_id"))
    .select_from(products)
    .outerjoin(orders, orders.c.product_id == products.c.id)
    .order_by(products.c.id, orders.c.id)
)

with engine.connect() as conn:
    for row in conn.execute(query):
        print(row.name, row.order_id)