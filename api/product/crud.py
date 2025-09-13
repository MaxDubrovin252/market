from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from core.models import Product
from .schemas import ProductCreate


async def create_product(session:AsyncSession,product_in:ProductCreate)->Product:
    new_product = Product(**product_in.model_dump())
    session.add(new_product)
    await session.commit()
    return new_product


