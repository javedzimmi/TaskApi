from pydantic import BaseModel, Field,EmailStr
from typing import Annotated

class UserLogin(BaseModel):
    email:Annotated[EmailStr ,Field(max_length=100,description="Email enter max length 100 char")]
    password:Annotated[str,Field(min_length=8, max_length=1000, description="password enter min length 8 char")]
    timezone: str | None = None
    
class LoginResponse(BaseModel):
    id:int
    name:str
    email:EmailStr
    
class Config:
    orm_mode = True