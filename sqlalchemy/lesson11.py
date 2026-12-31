from sqlalchemy import select
from sqlalchemy.orm import Session


from models import Product
from tables import engine

with Session(engine) as session:
    products = session.scalars(select(Product).order_by(Product.id)).all()
    for product in products:
        print(product.name, product.stock, product.is_available())