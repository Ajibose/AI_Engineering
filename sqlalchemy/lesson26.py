from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from models import Product
from tables import engine

delivery = [
    {"name": "Oraimo 20000mAh power bank", "price_naira": 21000, "stock": 20, "colour": "black"},
    {"name": "USB-C cable 1m", "price_naira": 2450, "stock": 50, "colour": "white"},
    {"name": "Anker 20W charger", "price_naira": 9800, "stock": 25, "colour": "white"},
]

stmt = insert(Product).values(delivery)
stmt = stmt.on_conflict_do_update(
    index_elements=["name"],
    set_={
        "price_naira": stmt.excluded.price_naira,
        "stock": Product.stock + stmt.excluded.stock,
    },
)

with Session(engine) as session, session.begin():
    session.execute(stmt)

with Session(engine) as session:
    for product in session.scalars(select(Product).order_by(Product.id)):
        print(product.name, product.price_naira, product.stock)