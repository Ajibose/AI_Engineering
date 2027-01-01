from sqlalchemy.orm import Session

from models import Product
from tables import engine

with Session(engine) as session, session.begin():
    session.add_all([
        Product(name="Oraimo 20000mAh power bank", price_naira=18750, stock=37),
        Product(name="USB-C cable 1m", price_naira=2300, stock=112),
        Product(name="Tecno phone case", price_naira=3500, stock=0),
    ])