from pydantic import BaseModel
from typing import Optional,List

class RoleCreate(BaseModel):
    name:str
    permissions:Optional[List[int]]=[]
    
class RoleUpdate(BaseModel):
    name:Optional[str]
    permissions:Optional[list[int]]    
    
class Config:
    orm_mode=True