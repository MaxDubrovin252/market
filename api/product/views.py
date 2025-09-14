from fastapi import APIRouter, Depends, Path, HTTPException
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from core.models import db_helper
from .schemas import ProductCreate, ProductUpdate
from . import crud

router = APIRouter(prefix="/products")

@router.post("/")
async def create_product(product:ProductCreate, session:AsyncSession = Depends(db_helper.session_dependencies)):
    product_id = await crud.create_product(session=session, product_in=product)
    return {"id":product_id}

@router.get("/{product_id}")
async def get_product(product_id:Annotated[int,Path(ge=1)], session:AsyncSession = Depends(db_helper.session_dependencies)):
    product = await crud.get_by_id(session=session, id=product_id)
    if product is None:
        raise HTTPException(status_code=404, detail=f"product with id:{product_id} not found")
    return product

@router.get("/")
async def get_products(session:AsyncSession=Depends(db_helper.session_dependencies)):
    return await crud.get_all(session=session)


@router.patch("/{product_id}")
async def update_product(product_id:Annotated[int,Path(ge=1)], product_update:ProductUpdate, session:AsyncSession = Depends(db_helper.session_dependencies)):
    prod = await crud.update(session=session, id=product_id, product_update=product_update)
    if prod is None:
        raise HTTPException(status_code=404,detail="product cannot update")
    return {"new product":prod}

@router.delete("/{product_id}")
async def delete_product(product_id:Annotated[int,Path(ge=1)], session:AsyncSession = Depends(db_helper.session_dependencies)):
    status = await crud.delete(session=session, id=product_id)
    if status is False:
        raise HTTPException(status_code=404, detail="not found your product")
    return {"status":status}