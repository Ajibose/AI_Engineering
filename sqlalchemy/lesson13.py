from sqlalchemy.orm import Session

from models import Order, Product
from tables import engine


with Session(engine) as session:
    cable = session.get(Product, 2)
    print("Stock before:", cable.stock)

    cable.stock  = Product.stock - 3

    order = Order(product_id=2, quantity=3, customer_phone="07034567896")
    session.add(order)
    print("order id before commit:", order.id)

    session.commit()
    print("order id after commit:", order.id)
    print("stock after:", cable.stock)