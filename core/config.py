from pydantic_settings import BaseSettings
from pydantic import BaseModel
from dotenv import load_dotenv
import os
load_dotenv()

class DBSettigns(BaseModel):
    url:str = os.getenv("DB_URL")
    echo:bool = True
    

class JWTSettings(BaseModel):
    SecretKey:str = os.getenv("SECRET_KEY")
    Algo:str = os.getenv("ALGO")
    
    
    
class Settings(BaseSettings):
    db:DBSettigns = DBSettigns()
    jwt:JWTSettings = JWTSettings()
    
    
settings = Settings()