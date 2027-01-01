from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from models import Order, Product
from tables import engine

with Session(engine) as session:
    power_bank = session.get(Product, 1)
    power_bank.stock = Product.stock - 1
    session.add(Order(product_id=99, quantity=1, customer_phone="08031234567"))

    try:
        session.commit()
    except IntegrityError as error:
        print("order failed:", error.orig)
        session.rollback()

    print("stock after failure:", power_bank.stock)

    session.add(Order(product_id=1, quantity=1, customer_phone="09021187463"))
    session.commit()
    print("second order saved")