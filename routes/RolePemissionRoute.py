from fastapi import Depends,APIRouter,Request
from sqlalchemy.orm import Session
from auth.database import get_db
from utils.jwt_utils import get_currect_user

router=APIRouter()

from controllers.RolesPermission import(
    create_role,
    get_role_permissions,
    dlt_role_permission,
    update_role
)
 
from schema.RolePermissionSchema import RoleCreate,RoleUpdate

@router.post("/create")
async def role_permission(payload:RoleCreate,request:Request,db:Session=Depends(get_db),current_user=Depends(get_currect_user)):
    return await create_role(payload,db,current_user,request)

@router.get("/role_permission")
async def get_role_permission(db:Session=Depends(get_db),current_user=Depends(get_currect_user)):
    return await get_role_permissions(db,current_user)

@router.put("/role_update/{role_id}")
async def update_role_permission(role_id:int, payload:RoleUpdate,request:Request,db:Session=Depends(get_db),current_user=Depends(get_currect_user)):
    return await update_role(role_id,payload,db,current_user,request)

@router.delete("/role_per_dele/{role_id}")
async def delete_role_per(request:Request,role_id:int, db:Session=Depends(get_db),current_user=Depends(get_currect_user)):
    return await dlt_role_permission(role_id,db,current_user,request)