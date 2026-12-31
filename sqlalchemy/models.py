from decimal import Decimal

from sqlalchemy import Numeric, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(Text)
    price_naira: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    stock: Mappd[int]

    def is_available(self):
        return self.stock > 0