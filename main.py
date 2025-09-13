from fastapi import FastAPI 
import uvicorn
from fastapi import APIRouter
from api.product import router as product_router

app = FastAPI()
app.include_router(router=product_router)

if __name__=="__main__":
    uvicorn.run("main:app",reload=True)