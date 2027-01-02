import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from models import Base, Product
from tables import DATABASE_URL

test_engine = create_engine(DATABASE_URL + "_test")


@pytest.fixture(scope="session")
def tables():
    Base.metadata.drop_all(test_engine)
    Base.metadata.create_all(test_engine)

@pytest.fixture
def session(tables):
    with test_engine.connect() as conn:
        transaction = conn.begin()
        with Session(conn, join_transaction_mode="create_savepoint") as session:
            yield session

        transaction.rollback()


@pytest.fixture
def product_id(session):
    product = Product(name="Oraimo 20000mAh power bank", price_naira=21000, stock=57, colour="black")
    session.add(product)
    session.flush()
    new_id = product.id
    session.commit()
    return new_id