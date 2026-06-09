from pydantic import BaseModel,Field,EmailStr

from typing import Annotated,Optional,List
from datetime import datetime,date

class EmployeeCreate(BaseModel):
    name:Annotated[str,Field(max_length=100,description="name enter should be max 100 character")]
    email:Annotated[EmailStr,Field(max_length=254,description="email enter should be max 100 char")]
    password:Annotated[str,Field(max_length=1000,min_length=8 , description="password enter should be min 8 char and max 255 char")]
    confirm_password:Annotated[str,Field(max_length=1000, min_length=8,description="confirm pasword should be enter same as password")]
    
    designation_id: int

    # ================= PERSONAL INFO =================
    
    gender: str
    dob: date
    mobile_number: str
    personal_email: Optional[EmailStr] = None
    emergency_contact: Optional[str] = None
    blood_group: Optional[str] = None
    marital_status: Optional[str] = None
    current_address: str
    city: str
    state: str
    pin_code: str

    # ================= OFFICIAL / COMPANY INFO =================
    joining_date: date
    employment_type: str              # full-time / contract
   
    work_location: str
    shift: Optional[str] = None

    # ================= PROFESSIONAL INFO (OPTIONAL) =================
    
    total_experience_year:Optional[int]=None
    primary_skill: Optional[str] = None
    skill_level: Optional[str] = None
    experience_years: Optional[int] = None
    current_responsibility:Optional[str]=None
    probation_period_months:Optional[str]=None
    confirmationa_date:date

    # ================= EDUCATION INFO (OPTIONAL) =================
    
    highest_qualification: Optional[str] = None
    course_type: Optional[str] = None
    education_status: Optional[str] = None

    # ================= DOCUMENT INFO (OPTIONAL) =================
    document_type:Optional[str]=None
    document_file: Optional[str] = None
    document_number: Optional[str] = None



class EmployeeResponse(BaseModel):
    name:Annotated[str,Field(max_length=100,description="name enter should be max 100 character")]
    email:Annotated[EmailStr,Field(max_length=254,description="email enter should be max 100 char")]
   
    
    class Config:
        orm_mode = True