from sqlalchemy.orm import Session

from models import Order, Product
from tables import engine

with Session(engine) as session:
    cable = session.get(Product, 2)
    print("initial:", cable.stock)
    cable.stock = Product.stock - 3

    order = Order(product_id=2, quantity=3, customer_phone="07034567896")
    session.add(order)
    print("before flush:", order.id)

    session.flush()
    print("after flush:", order.id)

    session.rollback()

with Session(engine) as session:
    print("stock saved:", session.get(Product, 2).stock)
    print("order saved:", session.get(Order, 1))