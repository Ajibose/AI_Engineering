from sqlalchemy import func, select
from sqlalchemy.orm import Session

from models import Order, OrderItem
from tables import engine

with Session(engine) as session, session.begin():
    order = session.get(Order, 5)
    session.delete(order)

with Session(engine) as session:
    print("order:", session.get(Order, 5))
    count = session.scalar(
        select(func.count()).select_from(OrderItem).where(OrderItem.order_id == 5)
    )
    print("items left:", count)