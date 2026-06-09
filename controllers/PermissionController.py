
from fastapi import HTTPException,status
from fastapi.responses import JSONResponse
from models.PermissionModel import permission
from models.RolePermissionMapping import RolePermission 
from utils.activity_logger import log_user_activity
from ToastKeys.ToastMessageKeys import ToastMessageKeys

import logging
from sqlalchemy import text
from controllers import Helper
logger = logging.getLogger(__name__)

def normalize_module(module:str)->str:
    return module.strip().capitalize()

def normalize_action(action:str)->str:
    return action.strip().capitalize()
def generate_permission_name(module:str,action:str)->str:
    return f"{module.upper()}_{action.upper()}"


async def CreatePermission(payload,db,current_user,request):
    if not (current_user.is_company or current_user.is_super_admin ):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            details=ToastMessageKeys.ACCESS_DENIED)
    
    
    module=normalize_module(payload.module)
    action=normalize_action(payload.action)
    
    permission_name=generate_permission_name(module,action)
    
    company_id = None if current_user.is_super_admin  else current_user.id
    
    existing_permission=db.query(permission).filter(permission.name == permission_name,permission.company_id == company_id).first()
    
    if existing_permission:
        log_user_activity(
                db=db,
                request=request,
                action_msg=ToastMessageKeys.PERMISSION_EXIST,
                currect_user={
                    "id":current_user.id,
                    "name":current_user.name,
                    "email":current_user.email
                }
            )
        
        raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=ToastMessageKeys.PERMISSION_EXIST
            )
    
    new_permission=permission(
        module=module,
        action=action,
        name=permission_name,
        created_by=current_user.id,
        company_id=company_id
        
        )
    db.add(new_permission)
    db.commit()
    db.refresh(new_permission)
    log_user_activity(
                db=db,
                request=request,
                action_msg=ToastMessageKeys.PERMISSION_CREATE,
                currect_user={
                    "id":current_user.id,
                    "name":current_user.name,
                    "email":current_user.email
                }
            )
    return{
        "success":True,
        "message":ToastMessageKeys.PERMISSION_CREATE,
        "data":{
            "id":new_permission.id,
            "module":new_permission.module,
            "action":new_permission.action,
            "name":new_permission.name,
            "created_by":current_user.id,
            "created_by_name":current_user.name
            
        }
    }
    
async def list_permission(db,current_user):
    if not (current_user.is_company or current_user.is_super_admin):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            details=ToastMessageKeys.ACCESS_DENIED)
    
    if current_user.is_super_admin :
        
        permissions = db.query(permission).all()
    else:
        permissions=db.query(permission).filter(permission.company_id == current_user.id).all()
    
    return {
        "success":True,
        
        "data":[{
            "id":p.id,
            "module":p.module,
            "action":p.action,
            "name":p.name,
            "created_at":p.created_at,
            "created_by":p.created_by,
            "created_by_name":p.creator.name if p.creator else None,
            "updated_at":p.updated_at,
            "updated_by":p.updated_by,
            "updated_by_name":p.updater.name if p.updater else None
            
        }
        for p in permissions    
        ]}

async def list_commonsearch(payload,db, current_user, skip: int = 0, limit: int = 10):
    try:
        searchterm = payload.searchterm
        orderbyName = payload.orderbyName
        sortedby = payload.sortedby
        
        if searchterm or orderbyName:

            pageNumber = payload.pageNumber
            pagination = payload.pagination

            orderbyName = payload.orderbyName or ""
            sortedby = payload.sortedby or ""

            sp_name = "permission_sp"

            query = text(f"""
                EXEC {sp_name}
                    @searchterm = :searchterm,
                    @pageNumber = :pageNumber,
                    @pagination = :pagination,
                    @orderbyName = :orderbyName,
                    @sortedby = :sortedby
            """)

            result = db.execute(query, {
                'searchterm': searchterm,
                "pageNumber": pageNumber,
                "pagination": pagination,
                "orderbyName": orderbyName,
                "sortedby": sortedby
            })

            rows = result.mappings().all()

            return {
                "success": True,
                "total": len(rows),
                "data": [dict(row) for row in rows]
            }
        
    except HTTPException as http_error:
        raise http_error

    # Database ya kisi aur error ke liye
    except Exception as e:

        logger.error(f"Error in list_commonsearch: {str(e)}")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Something went wrong while fetching permissions"
        )
        
       

async def update_permission(perm_id, payload, db,current_user,request):
    
    if not (current_user.is_company or current_user.is_super_admin):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            details=ToastMessageKeys.ACCESS_DENIED)
    
    query = db.query(permission).filter(permission.id == perm_id)
    
    if not current_user.is_super_admin:
        query = query.filter(permission.company_id == current_user.id)
        
    permis = query.first()
    
    if not permis:
        log_user_activity(
                db=db,
                request=request,
                action_msg=ToastMessageKeys.PERMISSION_FOUND,
                currect_user={
                    "id":current_user.id,
                    "name":current_user.name,
                    "email":current_user.email
                }
            )
        
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=ToastMessageKeys.PERMISSION_FOUND
        )

    module=normalize_module(payload.module)
    action=normalize_action(payload.action)
    
    
    
    new_name = generate_permission_name(module,action)
    
    company_id = None if current_user.is_super_admin else current_user.id
    


    #  DUPLICATE CHECK (except current permission)
    existing_permission = (db.query(permission).filter(permission.name == new_name,permission.company_id == company_id ,permission.id != perm_id).first()
    )

    if existing_permission:
        log_user_activity(
                db=db,
                request=request,
                action_msg=ToastMessageKeys.UPDATE_PERMISSION_EXIST,
                currect_user={
                    "id":current_user.id,
                    "name":current_user.name,
                    "email":current_user.email
                }
            )
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=ToastMessageKeys.UPDATE_PERMISSION_EXIST
        )

    # ✅ UPDATE ALL FIELDS
    permis.module = module
    permis.action = action
    permis.name = new_name
    permis.updated_by=current_user.id
    

    db.commit()
    db.refresh(permis)
    log_user_activity(
                db=db,
                request=request,
                action_msg=ToastMessageKeys.PERMISSION_UPDATE,
                currect_user={
                    "id":current_user.id,
                    "name":current_user.name,
                    "email":current_user.email
                }
            )

    return {
        "success": True,
        "message": ToastMessageKeys.PERMISSION_UPDATE,
        "data": {
            "id": permis.id,
            "module": permis.module,
            "action": permis.action,
            "name": permis.name,
            "updated_at": permis.updated_at,
            "updated_by":current_user.id,
            "updated_by_name":current_user.name
        }
    }

    
async def delete_permission(perm_id,db,current_user,request):
    if not (current_user.is_company or current_user.is_super_admin):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            details=ToastMessageKeys.ACCESS_DENIED)
    
    query = db.query(permission).filter(permission.id == perm_id)
    
    if not current_user.is_super_admin:
        query = query.filter(permission.company_id == current_user.id)

    perm = query.first()
    
    if not perm:
        log_user_activity(
                db=db,
                request=request,
                action_msg=ToastMessageKeys.PERMISSION_NOT_FOUND,
                currect_user={
                    "id":current_user.id,
                    "name":current_user.name,
                    "email":current_user.email
                }
            )
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=ToastMessageKeys.PERMISSION_NOT_FOUND
        )
        
    role_perms=db.query(RolePermission).filter(RolePermission.permission_id == perm_id).all()
    for rp in role_perms:
        db.delete(rp)
    
   
    db.delete(perm)
    db.commit()
    
    log_user_activity(
                db=db,
                request=request,
                action_msg=ToastMessageKeys.PERMISSION_DELETE,
                currect_user={
                    "id":current_user.id,
                    "name":current_user.name,
                    "email":current_user.email
                }
            )
    return{
        "success":True,
        "message":ToastMessageKeys.PERMISSION_DELETE
    }