from pydantic import BaseModel
from datetime import date
class TaskBase(BaseModel):
    user_id: int 
    description:str
    start_date:date
    end_date:date
    status:str="Pending"
    

class TaskResponse(TaskBase):
    id: int
    user_id: int

class Config:
        orm_mode = True
        