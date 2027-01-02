import time
from threading import Thread

from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session
from psycopg.errors import DeadlockDetected

from models import Product
from tables import engine

def buy(name, product_ids):
    with Session(engine) as session, session.begin():
        for product_id in product_ids:
            product = session.get(Product, product_id, with_for_update=True)
            print(name, "locked", product_id)
            product.stock = Product.stock - 1
            time.sleep(1)

        print(name, "done")

def buy_with_retry(name, product_ids):
    for attempt in range(1, 4):
        try:
            return buy(name, product_ids)
        except OperationalError as error:
            if not isinstance(error.orig, DeadlockDetected):
                raise
            print(f"{name} attempt {attempt} failed {type(error.orig).__name__}")
            time.sleep(0.5 * attempt)

    raise RuntimeError("still failing after 3 attempts")

ada = Thread(target=buy_with_retry, args=("Ada", [1, 2]))
bola = Thread(target=buy_with_retry, args=("Bola", [2, 1]))

ada.start()
bola.start()
ada.join()
bola.join()