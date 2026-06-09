from models.UserModel import UserModel
from fastapi import HTTPException
from models.UserRoleMapping import UserRole
from fastapi import HTTPException,status
from models.RoleModel import Role
from sqlalchemy import or_
from ToastKeys.ToastMessageKeys import ToastMessageKeys


async def assign_role(user_id: int, payload, db, current_user):
    user = db.query(UserModel).filter(UserModel.id == user_id).first()
    if not user:
        raise HTTPException(404, ToastMessageKeys.USER_NOT_FOUND)

    role = db.query(Role).filter(Role.id == payload.role_id).first()
    if not role:
        raise HTTPException(400, ToastMessageKeys.ROLE_NOT_FOUND)

    db.query(UserRole).filter(UserRole.user_id == user_id).delete()

    db.add(UserRole(user_id=user_id, role_id=payload.role_id))

    # 🔹 audit
    user.updated_by = current_user.id

    db.commit()
    db.refresh(user)   # ⭐ important

    return {
        "success": True,
        "message": ToastMessageKeys.ROLE_ASSIGN,
        "user": {
            "id": user.id,
            "name": user.name,
            "email": user.email,

            # 🔥 audit fields
            "created_at": user.created_at,
            "updated_at": user.updated_at,
            "created_by": user.created_by,
            "updated_by": user.updated_by
        },
        "role": {
            "id": role.id,
            "name": role.name
        }
    }

async def get_user_role(db,current_user):
    if not(current_user.is_company or current_user.is_super_admin):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            details=ToastMessageKeys.ACCESS_DENIED)
    if current_user.is_super_admin:
        users = db.query(UserModel).filter(UserModel.trash == False,or_(UserModel.is_archived == False,UserModel.is_archived == None)).all()
    else:
        users = db.query(UserModel).filter( UserModel.trash == False ,or_(UserModel.is_archived==False),
                                           UserModel.company_id == current_user.id,
                                           UserModel.is_company == False,
                                        
                                           UserModel.id != current_user.id).all()
    result = []
    

    for user in users:
        roles = (
            db.query(Role)
            .join(UserRole, Role.id == UserRole.role_id)
            .filter(UserRole.user_id == user.id)
            .all()
        )

        result.append({
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "is_active": user.is_active,
            "last_login_at": user.last_login_at,
            "last_logout_at": user.last_logout_at,
            # 🔥 audit fields
            "created_at": user.created_at,
            "created_by": user.created_by,
            "created_by_name":user.creator.name if user.creator else None,
            "updated_at": user.updated_at,
            
            "updated_by": user.updated_by,
            "updated_by_name": user.updater.name if user.updater else None,
            
            

            "roles": [
                {
                    "id": role.id,
                    "name": role.name
                } for role in roles
            ],
            "role_ids": [role.id for role in roles]
        })

    return {
        "success": True,
        "data": result
    }

async def archive_user_role(db,current_user):
    if not(current_user.is_company or current_user.is_super_admin):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            details=ToastMessageKeys.ACCESS_DENIED)
    if current_user.is_super_admin:
        users=db.query(UserModel).filter(UserModel.is_archived == True).all()
    else:
        users=db.query(UserModel).filter(UserModel.is_archived == True,
                                         UserModel.company_id == current_user.id).all()
        
    result=[]
    for user in users:
        roles=(
            db.query(Role).join(UserRole,Role.id == UserRole.role_id).filter(UserRole.user_id == user.id).all()
        )
        result.append({
            "id":user.id,
            "name":user.name,
            "email":user.email,
            "is_active":user.is_active,
            "last_login_at": user.last_login_at,
            "last_logout_at": user.last_logout_at,
            "archived_at":user.archived_at,
            
            # 🔥 audit fields
            "created_at": user.created_at,
            "updated_at": user.updated_at,
            "created_by": user.created_by,
            "updated_by": user.updated_by,
            "roles":[
                {
                    "id":role.id,
                    "name":role.name
                    
                }for role in roles
            ],
            "roles_ids":[role.id for role in roles]
            
        })
    return {
        "success":True,
        "data":result
    }
       
async def delete_user_and_role(user_id, db, current_user):
    if not (current_user.is_company or current_user.is_super_admin):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            details=ToastMessageKeys.ACCESS_DENIED)

    if not current_user.is_super_admin and user_id == current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                            details=ToastMessageKeys.COMPANY_CANOT_DELETE_ITSELF)

    query = db.query(UserModel).filter(UserModel.id == user_id)

    if not current_user.is_super_admin:
        query = query.filter(UserModel.company_id == current_user.id)

    user = query.first()
    if not user:
        raise HTTPException(404, ToastMessageKeys.USER_NOT_FOUND)

    try:
        # 🔥 FIRST: delete mapping rows (IMMEDIATE SQL)
        db.query(UserRole).filter(
            UserRole.user_id == user.id
        ).delete(synchronize_session=False)

        # 🔥 THEN: delete user
        db.delete(user)

        db.commit()
    except Exception:
        db.rollback()
        raise

    return {
        "success": True,
        "message": ToastMessageKeys.DELETE_USER_ROLE
    }

async def edit_user_role(user_id,payload,db,current_user):
    if not (current_user.is_company or current_user.is_super_admin):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            details=ToastMessageKeys.ACCESS_DENIED)
    query=db.query(UserModel).filter(UserModel.id == user_id)
    
    if not current_user.is_super_admin:
        query=query.filter(UserModel.company_id == current_user.id)
    
    user=query.first()
    
    
    if not user:
        raise HTTPException(404, ToastMessageKeys.USER_NOT_FOUND)
    
    role_query=db.query(Role).filter(Role.id == payload.role_id)
    if not current_user.is_super_admin:
        role_query=role_query.filter(Role.company_id == current_user.id)
    role=role_query.first()
    if not role:
        raise HTTPException(400, ToastMessageKeys.USER_NOT_FOUND)
       
    try:
        db.query(UserRole).filter(UserRole.user_id == user_id).delete()
    
   
       
        db.add(UserRole(user_id=user_id , role_id=role.id))
        db.commit()
        
    except Exception:
       db.rollback()
       raise
    return {
        "success":True,
            "message":ToastMessageKeys.USER_ROLE_UPDATE,
            "user_id":user.id,
            "role":{
                "id":role.id,
                "name":role.name
            }
            }
      
async def get_role(db,current_user):
    if not (current_user.is_company or current_user.is_super_admin):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            details=ToastMessageKeys.ACCESS_DENIED)
    
    query=db.query(Role)
    
    if not current_user.is_super_admin:
        query=query.filter(Role.company_id == current_user.id)
    role=query.all()
    return {"data":role}