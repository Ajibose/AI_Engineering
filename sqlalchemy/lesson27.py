from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Order
from tables import engine

# offset pagination
def page_by_number(session, page):
    query = select(Order).order_by(Order.id.desc()).limit(5).offset((page-1) * 5)
    return session.scalars(query).all()

# keyset pagination
def page_after(session, last_id=None):
    query = select(Order).order_by(Order.id.desc()).limit(5)
    if last_id is not None:
        query = query.where(Order.id < last_id)
    return session.scalars(query).all()

with Session(engine) as session, session.begin():
    print("====================================")
    print("offset pagination: last id appears in both pages because of the new order in between which pushes all down by 1")
    print("page 1:", [order.id for order in page_by_number(session, 1)])

    o = Order(customer_phone="08099887766")
    session.add(o)
    #session.flush()


    print("page 2:", [order.id for order in page_by_number(session, 2)])
    print("=======================================")
    print("keyset pagination: Avoids the issue with offset pagination")
    last_id = None
    while True:
        page = page_after(session, last_id)
        if not page:
            break
        print([order.id for order in page])
        last_id = page[-1].id        # the last order shown 