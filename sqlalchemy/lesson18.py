from sqlalchemy.orm import Session

from models import Product
from tables import engine

with Session(engine) as session:
    power_bank = session.get(Product, 1)
    print("number of orders:", len(power_bank.orders))
    for order in power_bank.orders:
        print(order.id, order.customer_phone)