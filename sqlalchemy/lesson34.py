import asyncio

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import selectinload

from models import Order
from tables import DATABASE_URL

async_engine = create_async_engine(DATABASE_URL)

async def main():
    async with AsyncSession(async_engine) as session:
        query = select(Order).options(selectinload(Order.items)).order_by(Order.id).limit(3)
        orders = (await session.scalars(query)).all()
        for order in orders:
            print(order.id, order.customer_phone, len(order.items))

    await async_engine.dispose()

asyncio.run(main())