from sqlalchemy import func, select
from tables import engine, orders, products

avg_price = select(func.avg(products.c.price_naira)).scalar_subquery()

query = (
    select(products.c.name, products.c.price_naira)
    .where(products.c.price_naira > avg_price)
)

query2 = (
    delete(products)
    .where(products.c.id.not_in(select(orders.c.product_id)))
)

print(query)
with engine.connect() as conn:
    for row in conn.execute(query):
        print(row.name,  row.price_naira) 