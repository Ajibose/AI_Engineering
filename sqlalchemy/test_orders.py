import pytest
from fastapi import HTTPException

from app import OrderIn, create_order
from models import Product

def test_order_reduces_stock(session, product_id):
    data = OrderIn(product_id=product_id, quantity=40, phone="08022334455")
    create_order(data, session)
    assert session.get(Product, product_id).stock == 17

def test_cannot_buy_more_than_stock(session, product_id):
    data = OrderIn(product_id=product_id, quantity=58, phone="08031234567")
    with pytest.raises(HTTPException) as error:
        create_order(data, session)

    assert error.value.detail == "only 57 left"

def test_product_does_not_exist(session):
    data = OrderIn(product_id=99, quantity=1, phone="08031234567")

    with pytest.raises(HTTPException) as error:
        create_order(data, session)

    assert error.value.status_code == 404
    assert error.value.detail == "product not found"