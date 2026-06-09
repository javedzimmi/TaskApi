from pydantic import BaseModel
from datetime import datetime

class designationCreate(BaseModel):
    name:str
    

class designationUpdate(BaseModel):
    name:str
    
class Config:
        orm_mode = True