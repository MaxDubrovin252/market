from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from core.models import db_helper
from .schemas import ProductCreate
from . import crud

router = APIRouter(prefix="/products")

@router.post("/")
async def create_product(product:ProductCreate, session:AsyncSession = Depends(db_helper.session_dependencies)):
    return await crud.create_product(session=session, product_in=product)

