from sqlalchemy import func, select
from tables import engine, orders, products

query = (
    select(
        products.c.name,
        func.count(orders.c.id).label("order_count"),
        func.sum(orders.c.quantity).label("units_sold"),
    )
    .select_from(products)
    .outerjoin(orders, orders.c.poduct_id == products.c.id)
    .group_by(products.c.id, products.c.name)
    .order_by(products.c.id)
)

query2 = (
    select(
        func.sum(products.c.price_naira * func.sum(orders.c.quantity)).label("money_made")
    )
    .select_from(products)
    .outerjoin(orders, orders.c.poduct_id == products.c.id)
    .group_by(products.c.id, products.c.name)
    .where(func.sum(orders.c.quantity) > 0)
    .desc("money_made")
)

with engine.connect() as conn:
    for row in conn.execute(query):
        print(row.name, row.order_count, row.units_sold)