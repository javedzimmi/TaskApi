from models.RoleModel import Role
from fastapi import HTTPException,status
from models.PermissionModel import permission
from models.RolePermissionMapping import RolePermission
from models.RolePermissionMapping import RolePermission
from models.RoleModel import Role
from models.PermissionModel import permission
from sqlalchemy.exc import SQLAlchemyError
from utils.activity_logger import log_user_activity

from ToastKeys.ToastMessageKeys import ToastMessageKeys


async def create_role(payload,db,current_user,request):
    try:
        if not(current_user.is_company or current_user.is_super_admin):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            details=ToastMessageKeys.ACCESS_DENIED)
        
        company_id = None if current_user.is_super_admin  else current_user.id
        
        if db.query(Role).filter(Role.name == payload.name.strip().capitalize(),
                                 Role.company_id == company_id).first():
            log_user_activity(
                db=db,
                request=request,
                action_msg=ToastMessageKeys.ROLE_EXIST,
                currect_user={
                    "id":current_user.id,
                    "name":current_user.name,
                    "email":current_user.email
                }
            )
            raise HTTPException(400, ToastMessageKeys.ROLE_EXIST)
    
        role=Role(name=payload.name.strip().capitalize(),
                created_by=current_user.id ,
                company_id =company_id)
        db.add(role)
        db.commit()
        db.refresh(role)
    
        for pid in payload.permissions or []:
            if not db.query(permission).filter(permission.id == pid).first():
                log_user_activity(
                db=db,
                request=request,
                action_msg=f"Permission id {pid} not found",
                currect_user={
                    "id":current_user.id,
                    "name":current_user.name,
                    "email":current_user.email
                }
            )
                
                raise HTTPException(400, f"Permission id {pid} not found")
        
            db.add(RolePermission(role_id=role.id, permission_id=pid,company_id=current_user.id))
    
        db.commit()
        log_user_activity(
                db=db,
                request=request,
                action_msg=ToastMessageKeys.ROLE_CREATE,
                currect_user={
                    "id":current_user.id,
                    "name":current_user.name,
                    "email":current_user.email
                }
            )
        return {
        "success": True,
        "message":ToastMessageKeys.ROLE_CREATE,
        "data": {
            "role_id": role.id,
            "role_name": role.name,
            "created_at": role.created_at,
            "created_by": role.created_by,
            "created_by_name": role.creator.name if role.creator else None
        }
        
        }
    except HTTPException:
        db.rollback() 
        raise
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
                            detail=ToastMessageKeys.INTERNAL_SERVER_ERROR)

#----------------get all permission roles
    
async def get_role_permissions(db,current_user):
    if not(current_user.is_company or current_user.is_super_admin):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            details=ToastMessageKeys.ACCESS_DENIED)
    
    role_query=db.query(Role)
    
    if not current_user.is_super_admin:
        role_query=role_query.filter(Role.company_id == current_user.id)
        
    roles=role_query.all()
    
    result=[]
    for role in roles:
        role_permissions=(db.query(RolePermission).filter(RolePermission.role_id == role.id).all())
    
    
        permission_list=[]
        for rp in role_permissions:
        
            perm=(db.query(permission).filter(permission.id == rp.permission_id).first())
            if perm:
                permission_list.append({
                    "permission_id":perm.id,
                    "permission_name":perm.name
                })
        
        result.append({
            "role_id":role.id,
            "role_name":role.name,
            "created_at":role.created_at,
            "updated_at":role.updated_at,
            "created_by": role.created_by,
            "created_by_name": role.creator.name if role.creator else None,
            "updated_by": role.updated_by,
            "updated_by_name": role.updater.name if role.updater else None,
            "permissions":permission_list,
            
        })  
        
    return {
        "success":True,
        "data":result
    }
    

async def update_role(role_id,payload,db,current_user,request):
    
    if not (current_user.is_company or current_user.is_super_admin):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            details=ToastMessageKeys.ACCESS_DENIED)
    
    query=db.query(Role).filter(Role.id == role_id)
    if not current_user.is_super_admin:
        query=query.filter(Role.company_id == current_user.id)
        
    role=query.first()
    if not role:
        log_user_activity(
                db=db,
                request=request,
                action_msg=ToastMessageKeys.ROLE_NOT_FOUND,
                currect_user={
                    "id":current_user.id,
                    "name":current_user.name,
                    "email":current_user.email
                }
            )
        raise HTTPException(404, ToastMessageKeys.ROLE_NOT_FOUND)
    
    
    if payload.name:
        new_name=payload.name.strip().capitalize()
        exists=db.query(Role).filter(Role.name == new_name , 
                                     Role.company_id == role.company_id,
                                     Role.id !=role_id
                                     ).first()
        if exists:
            raise HTTPException(400,ToastMessageKeys.ROLE_EXIST)
        role.name=new_name
    role.updated_by = current_user.id 
    
        
    db.query(RolePermission).filter(RolePermission.role_id == role_id).delete()
    
    
    for pid in payload.permissions or []:
        perm=db.query(permission).filter(permission.id == pid).first()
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
            
            raise HTTPException(404,ToastMessageKeys.PERMISSION_NOT_FOUND)
        
        
        db.add(RolePermission(role_id = role_id, permission_id = pid))
        
        
    db.commit()
    db.refresh(role)
    log_user_activity(
                db=db,
                request=request,
                action_msg=ToastMessageKeys.ROLE_UPDATE,
                currect_user={
                    "id":current_user.id,
                    "name":current_user.name,
                    "email":current_user.email
                }
            )
            
    return{
        "success":True,
        "message":ToastMessageKeys.ROLE_UPDATE,
        "role_id":role.id,  
        "role_name":role.name,
        "updated_at": role.updated_at,
        "updated_by": role.updated_by,
        "updated_by_name": role.updater.name if role.updater else None
    }
    
    
async def dlt_role_permission(role_id,db,current_user,request):
    if not (current_user.is_company or current_user.is_super_admin):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            details=ToastMessageKeys.ACCESS_DENIED)
    query=db.query(Role).filter(Role.id == role_id)
    if not current_user.is_super_admin:
        query=query.filter(Role.company_id == current_user.id)
    role=query.first()
    if not role:
        log_user_activity(
                db=db,
                request=request,
                action_msg=ToastMessageKeys.ROLE_NOT_FOUND,
                currect_user={
                    "id":current_user.id,
                    "name":current_user.name,
                    "email":current_user.email
                }
            )
        raise HTTPException(404, ToastMessageKeys.ROLE_NOT_FOUND)
    
    role_permission=db.query(RolePermission).filter(RolePermission.role_id == role.id).all()
    print("ROLE PERMISSIONS:", role_permission)
    
    for rp in role_permission:
        db.delete(rp)
  
    
    
    db.delete(role)
    db.commit()
    log_user_activity(
                db=db,
                request=request,
                action_msg=ToastMessageKeys.ROLE_DELETE,
                currect_user={
                    "id":current_user.id,
                    "name":current_user.name,
                    "email":current_user.email
                }
            )
    return {
        "success":True,
        "message":ToastMessageKeys.ROLE_DELETE
    }