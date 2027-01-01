from decimal import Decimal
from datetime import datetime

from sqlalchemy import Numeric, Text, CheckConstraint, DateTime, ForeignKey, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(Text)
    price_naira: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    stock: Mapped[int] = mapped_column(
        CheckConstraint("stock >= 0", name="stock_not_negative")
    )
        orders: Mapped[list["Order"]] = relationship(back_populates="product")

    def is_available(self):
        return self.stock > 0


class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    quantity: Mapped[int] = mapped_column(
        CheckConstraint("quantity >= 1", name="quantity_cannot_be_less_than_one")
    )
    customer_phone: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    product: Mapped["Product"] = relationship(back_populates="orders")