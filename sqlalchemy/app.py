from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload, selectinload

from models import Order, OrderItem, Product
from tables import engine

from pydantic import BaseModel, Field
from decimal import Decimal
import time

app = FastAPI()

class ProductOut(BaseModel):
    id: int
    name: str
    price_naira: Decimal
    stock: int


class OrderIn(BaseModel):
    product_id: int
    quantity: int = Field(ge=1)
    phone: str


def get_session():
    with Session(engine) as session:
        yield session


@app.get("/orders/{order_id}")
def read_order(order_id: int, session: Session = Depends(get_session)):
    query = (
        select(Order)
        .where(Order.id == order_id)
        .options(selectinload(Order.items).joinedload(OrderItem.product))
    )

    order = session.scalars(query).one_or_none()
    if order is None:
        raise HTTPException(status_code=404, detail="order not found")

    return {
        "id": order.id,
        "phone": order.customer_phone,
        "items": [
            {"product": item.product.name, "quantity": item.quantity}
            for item in order.items
        ],
    }

@app.get("/products", response_model=list[ProductOut])
def list_products(session: Session = Depends(get_session)):
    query = select(Product)

    products = session.scalars(query).all()

    return products

@app.post("/orders", status_code=201)
def create_order(data: OrderIn, session: Session = Depends(get_session)):
    # This makes multiple request at the sametimerace, lock the row during select
    # product = session.get(Product, data.product_id)
    product = session.get(Product, data.product_id, with_for_update=True)
    if product is None:
        raise HTTPException(status_code=404, detail="product not found")
    if product.stock < data.quantity:
        raise HTTPException(status_code=409, detail=f"only {product.stock} left")

    time.sleep(6)  # to give time to test

    product.stock = product.stock - data.quantity
    order = Order(customer_phone=data.phone)
    order.items.append(OrderItem(
        product=product, quantity=data.quantity, unit_price_naira=product.price_naira
    ))

    session.add(order)
    session.commit()

    return {"order_id": order.id}