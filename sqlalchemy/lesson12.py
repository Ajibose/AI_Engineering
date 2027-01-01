from sqlalchemy import insert, update
from sqlalchemy.exc import IntegrityError

from models import Base, Product
from tables import engine

Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)

with engine.begin() as conn:
    conn.execute(insert(Product), [
        {"name": "Oraimo 20000mAh power bank", "price_naira": 18750, "stock": 37},
        {"name": "USB-C cable 1m", "price_naira": 2300, "stock": 112},
        {"name": "Tecno phone case", "price_naira": 3500, "stock": 1},
    ])

try:
    with engine.begin() as conn:
        conn.execute(update(Product).values(stock=Product.stock - 1))
except IntegrityError as error:
    print("refused:", error.orig)