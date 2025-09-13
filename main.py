from fastapi import FastAPI 
import uvicorn

app = FastAPI()

if __name__=='_main__':
    uvicorn.run('main:app')