from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload, selectinload

from models import Order, OrderItem, Product
from tables import engine

from pydantic import BaseModel
from decimal import Decimal

app = FastAPI()

class ProductOut(BaseModel):
    id: int
    name: str
    price_naira: Decimal
    stock: int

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