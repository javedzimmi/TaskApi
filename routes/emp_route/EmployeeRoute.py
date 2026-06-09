from fastapi import APIRouter,Depends,Request
from sqlalchemy.orm import Session
from auth.database import get_db
from controllers.RefreshTokenController import refresh_token_controller
from utils.jwt_utils import get_currect_user

from schema.EmpSchema.EmployeeSchema import EmployeeCreate,EmployeeResponse
from controllers.EmpController.EmployeeController import create_emp,emp_details


router=APIRouter()


@router.post('/employee_create',response_model=[])
async def emp_create(emp_data:EmployeeCreate,db:Session=Depends(get_db),current_user=Depends(get_currect_user)):
    return await create_emp(emp_data,db,current_user)

@router.get("/emp_details/{user_id}")
async def get_employee(user_id:int,db:Session=Depends(get_db),current_user=Depends(get_currect_user)):
    return await emp_details(user_id,db,current_user)
