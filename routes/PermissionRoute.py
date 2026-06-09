from fastapi import APIRouter,Depends,Request
from sqlalchemy.orm import Session
from auth.database import get_db;
from utils.jwt_utils import get_currect_user


from controllers.PermissionController import(
    CreatePermission,
    list_permission,
    delete_permission,
    update_permission,
    list_commonsearch
)   

router=APIRouter()
from schema.PermissionSchema import PermissionCreate,PermissionUpdate,commonsearch

@router.post("/create-permission")
async def create(payload:PermissionCreate,request:Request,db:Session=Depends(get_db),current_user=Depends(get_currect_user)):
    return await CreatePermission(payload,db,current_user,request)

@router.get("/permission")
async def getpermission(db:Session=Depends(get_db),current_user=Depends(get_currect_user)):
    return await list_permission(db,current_user)

@router.put("/update_permission/{perm_id}")
async def update_perm(perm_id:int,payload:PermissionUpdate,request:Request,db:Session=Depends(get_db),current_user=Depends(get_currect_user)):
    return await update_permission(perm_id,payload,db,current_user,request)

@router.delete("/delete-permission/{perm_id}")
async def delete_perm(request:Request,perm_id:int , db:Session=Depends(get_db),current_user=Depends(get_currect_user)):
    return await delete_permission(perm_id,db,current_user,request)

@router.post("/common/search")
async def CommonSearchPermission(payload:commonsearch,db:Session=Depends(get_db),current_user=Depends(get_currect_user)):
    return await list_commonsearch(payload,db,current_user)