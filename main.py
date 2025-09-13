from fastapi import FastAPI 
import uvicorn
from fastapi import APIRouter

app = FastAPI()


if __name__=="__main__":
    uvicorn.run("main:app",reload=True)