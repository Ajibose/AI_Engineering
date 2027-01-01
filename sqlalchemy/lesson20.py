import random

from sqlalchemy import event, select
from sqlalchemy.orm import Session

from models import Order, OrderItem, Product
from tables import engine

random.seed(7)

with Session(engine) as session, session.begin():
    power_bank = session.get(Product, 1)
    cable = session.get(Product, 2)
    for _ in range(20):
        order = Order(customer_phone=f"080{random.randint(10000000, 99999999)}")
        for product in random.sample([power_bank, cable], random.randint(1, 2)):
            order.items.append(OrderItem(
                product=product,
                quantity=random.randint(1, 4),
                unit_price_naira=product.price_naira,
            ))
        session.add(order)

queries = 0


@event.listens_for(engine, "before_cursor_execute")
def count_query(*args):
    global queries
    queries += 1


with Session(engine) as session:
    orders = session.scalars(select(Order)).all()
    for order in orders:
        print(order.id, order.customer_phone, len(order.items))

    # solved using selectinload, so sends 2 queries instead of 21, one for the orders and one for all order items for all orders
    # query = select(Order).options(selectinload(Order.items))
    # orders = session.scalars(query).all()

print("queries sent:", queries)