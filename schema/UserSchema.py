from pydantic import BaseModel,Field,EmailStr
from typing import Annotated,Optional
from datetime import datetime

class UserCreate(BaseModel):
    name:Annotated[str,Field(max_length=100,description="name enter should be max 100 character")]
    email:Annotated[EmailStr,Field(max_length=254,description="email enter should be max 100 char")]
    password:Annotated[str,Field(max_length=1000,min_length=8 , description="password enter should be min 8 char and max 255 char")]
    confirm_password:Annotated[str,Field(max_length=1000, min_length=8,description="confirm pasword should be enter same as password")]
    
class UserResponse(BaseModel):
    id:int
    name:str
    email:EmailStr
    created_at:datetime | None=None
    updated_at:datetime | None=None
    


    
class resetPasswordSchema(BaseModel):
    email:EmailStr
    otp:str

    
class ForgotSchema(BaseModel):
    email:EmailStr
    

class SetPassword(BaseModel):
    email:EmailStr
    new_password:str
    confirm_password:str



class VerifyEmailSchema(BaseModel):
    email: str
    otp: str
class UserArchiveResponse(BaseModel):
    message: str
    user_id: int
    is_archived: bool
    archived_at: Optional[datetime] = None
    
    
    
    class Config:
        orm_mode = True
        
    

    