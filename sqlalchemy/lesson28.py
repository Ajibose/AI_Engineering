from sqlalchemy import func, select
from sqlalchemy.orm import Session

from models import OrderItem, Product
from tables import engine

position = func.row_number().over(
    partititon_by=OrderItem.product_id,
    order_by=(OrderItem.quantity.desc(), OrderItem.id)
).label("position")

ranked = (
    select(Product.name, OrderItem.order_id, OrderItem.quantity, position)
    .join(OrderItem.product)
    .subquery()
)

query = (
    select(ranked)
    .where(ranked.c.position <= 2)
    .order_by(ranked.c.name, ranked.c.position)
)

with Session(engine) as session:
    for row in session.execute(query):
        print(row.name, row.order_id, row.quantity, row.position)