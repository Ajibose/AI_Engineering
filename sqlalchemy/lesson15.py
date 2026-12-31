from sqlalchemy.orm import Session

from models import Product
from tables import engine

with Session(engine) as session:
    cable = session.get(Product, 2)
    print("before commit:", cable.name)

    cable.stock = Product.stock - 3
    session.commit()

    print("after commit:", cable.stock)

print("outside:", cable.name)