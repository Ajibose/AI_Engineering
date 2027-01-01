from sqlalchemy.orm import Session

from models import Order
from tables import engine

with Session(engine) as session, session.begin():
    session.add_all([
        Order(product_id=1, quantity=1, customer_phone="08031234567"),
        Order(product_id=2, quantity=3, customer_phone="07065550192"),
        Order(product_id=1, quantity=1, customer_phone="09021187463"),
    ])

with Session(engine) as session:
    order = session.get(Order, 2)
    print("product id:", order.product_id)
    print("product name:", order.product.name)
    print("total:", order.product.price_naira * order.quantity)
    