from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from core.models import Product
from .schemas import ProductCreate, ProductUpdate


async def create_product(session:AsyncSession,product_in:ProductCreate)->Product:
    new_product = Product(**product_in.model_dump())
    session.add(new_product)
    await session.commit()
    return new_product


async def get_all(session:AsyncSession)->list[Product]:
    stmt = select(Product).order_by(Product.id)
    res = await session.execute(statement=stmt)
    products = res.scalars().all()
    return list(products)


async def get_by_id(id:int, session:AsyncSession)->Product|None:
    stmt = select(Product).where(Product.id==id)
    res = await session.execute(statement=stmt)
    
    product = res.scalars().first()
    
    return product


async def update(session:AsyncSession,id:int, product_update:ProductUpdate):
    stmt = select(Product).where(Product.id==id)
    res = await session.execute(statement=stmt)
    product = res.scalars().first()
    if product is None:
        await session.rollback()
        return None  
    
    for name,value in product_update.model_dump().items():
        setattr(product, name, value)
        
        
    await session.commit()
    return product
        
async def delete(session:AsyncSession, id:int)->bool:
    stmt = select(Product).where(Product.id==id)
    res = await session.execute(statement=stmt)
    product = res.scalars().first()
    if product is None:
        return False
    await session.delete(product)
    await session.commit()
    return True
    
    
    