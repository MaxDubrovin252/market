from pydantic import BaseModel

class ProductBase(BaseModel):
    name:str
    description:str
    price:int
    
class Product(ProductBase):
    id:int
    
    
class ProductCreate(ProductBase):
    pass


class ProductUpdate(ProductBase):
    pass
