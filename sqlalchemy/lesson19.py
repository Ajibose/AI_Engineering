from sqlalchemy.orm import Session

from models import Order, OrderItem, Product
from tables import engine

with Session(engine) as session, session.begin():
    power_bank = session.get(Product, 1)
    cable = session.get(Product, 2)

    order = Order(customer_phone="08031234567")
    order.items.append(OrderItem(product=power_bank, quantity=1, unit_price_naira=power_bank.price_naira))
    order.items.append(OrderItem(product=cable, quantity=3, unit_price_naira=power_bank.price_naira))
    session.add(order)

with Session(engine) as session:
    order = session.get(Order, 1)
    total = 0
    for item in order.items:
        line_total = item.product.price_naira * item.quantity
        print(item.product.name, item.quantity, line_total)
        total += line_total
    print("total:", total)