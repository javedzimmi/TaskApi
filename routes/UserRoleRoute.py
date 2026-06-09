from fastapi import Depends,APIRouter
from sqlalchemy.orm import Session
from auth.database import get_db
from schema.UserRoleSchema import AssignRoleSchema,UpdateRoleSchema
from utils.jwt_utils import get_currect_user
from controllers.UserRoleController import(
    assign_role,
    get_user_role,
    delete_user_and_role,
    edit_user_role,
    get_role,
    archive_user_role
)

router=APIRouter()


@router.post("/assign-role")
async def role_assign(user_id:int, payload:AssignRoleSchema, db:Session=Depends(get_db),current_user=Depends(get_currect_user)):
    return await assign_role(user_id,payload,db)

@router.get("/role-user")
async def get_role_user(db:Session=Depends(get_db),current_user=Depends(get_currect_user)):
    return await get_user_role(db,current_user)

@router.delete("/delete-user-role/{user_id}")
async def delete_user_role(user_id:int , db:Session=Depends(get_db),current_user=Depends(get_currect_user)):
    return await delete_user_and_role(user_id,db,current_user)
@router.get("/role")
async def getRole(db:Session=Depends(get_db),current_user=Depends(get_currect_user)):
    return await get_role(db,current_user)

@router.put("/update_user/{user_id}")
async def update_user(user_id:int,payload:UpdateRoleSchema,db:Session=Depends(get_db),current_user=Depends(get_currect_user)):
    return await edit_user_role(user_id,payload,db,current_user)

@router.get("/archive_user")
async def archive_user(db:Session=Depends(get_db),current_user=Depends(get_currect_user)):
    return await archive_user_role(db,current_user)