from pydantic import BaseModel
from datetime import datetime
from typing import Optional
class PermissionCreate(BaseModel):
    
    module:str
    action:str
    
class commonsearch(BaseModel):
    searchterm: Optional[str] = ""
    pageNumber: Optional[int] = 0
    pagination: Optional[int] = 10

    orderbyName: Optional[str] = ""
    sortedby: Optional[str] = ""
    
    

    
    
class PermissionUpdate(BaseModel):
    module: str
    action: str
    
    class Config:
        orm_mode = True