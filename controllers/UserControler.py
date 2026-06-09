import re
from utils.activity_logger import log_user_activity

from fastapi import HTTPException,status
from fastapi.responses import JSONResponse
from models.UserModel import UserModel,utc_now
from utils.hash_utils import get_password_hash, verify_password
from utils.utils_token import create_access_token
from datetime import datetime,timedelta,timezone
from models.UserRoleMapping import UserRole
from sqlalchemy.orm import Session

from models.RoleModel import Role
from models.RolePermissionMapping import RolePermission
from models.PermissionModel import permission

from fastapi_mail import FastMail,MessageSchema
from config.email_config import conf

import random
 
from utils.lang_helper import toast
 
from ToastKeys.ToastMessageKeys import ToastMessageKeys
from utils.message_helper import get_toast_message

#-----------------------send_email_verify_otp------------------------

async def send_email_verify_otp(email:str,otp:str):
    message=MessageSchema(
        subject="Verify your email",
        recipients=[email],
        body=f"Your email verification OTP is {otp}. It is valid for 10 minutes.",
        subtype="plain"
    )
    fm=FastMail(conf)
    await fm.send_message(message)
    

async def verify_email_controller(payload,db,request):
    user=db.query(UserModel).filter(UserModel.email == payload.email).first()
    
    if not user:
        print("user not")
        raise HTTPException(404, ToastMessageKeys.USER_NOT_FOUND)
    
    if user.otp_verified:
        print("email already verify")
        return {"message": ToastMessageKeys.EMAIL_VERIFIED}
    
    if user.otp != payload.otp:
        print("invalid otp")
        raise HTTPException(400, ToastMessageKeys.INVALID_OTP)
    if datetime.utcnow() > user.otp_expiry:
        print("otpexpire")
        raise HTTPException(400, ToastMessageKeys.OTP_EXPIRED)
    
    user.otp_verified=True
    user.otp=None
    user.otp_expiry=None
    db.commit()
    return {
        "success": True,
        "message": ToastMessageKeys.EMAIL_VERIFIED_SUCCESS
    }





#-----------------------sign up company------------------------
async def sign_up_user(user_data, db,request):
    try:
        existing_user = db.query(UserModel).filter(UserModel.email == user_data["email"]).first()
        
            
        if existing_user:
            log_user_activity(
                db=db,
                request=request,
                action_msg=toast("EMAIL_EXIST",existing_user),
                currect_user={
                    "id":existing_user.id,
                    "name":existing_user.name,
                    "email":existing_user.email
                }
            )
            raise HTTPException(
                
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=toast("EMAIL_EXIST",existing_user)
            )

        if user_data.get("password") != user_data.get("confirm_password"):
            log_user_activity(
                db=db,
                request=request,
                action_msg=ToastMessageKeys.PASSWORD_NOT_MATCH,
                currect_user=None
            )
            # print("password not match")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=toast("PASSWORD_NOT_MATCH",existing_user)
                
            )

        password = user_data.get("password")
        password_pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*#?&])[A-Za-z\d@$!#%*?&]{8,}$'
        if not re.match(password_pattern, password):
            log_user_activity(
                db=db,
                request=request,
                action_msg=toast("WEAK_PASSWORD",existing_user),
                currect_user=None
            )
            print("enter valid password")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=toast("WEAK_PASSWORD",existing_user)
            )
            
        otp=str(random.randint(100000,999999))

        hashed_password = get_password_hash(user_data["password"])
        # user_data["password"] = hashed_password
        # user_data.pop("confirm_password")

        new_user = UserModel(
            name=user_data["name"],
            email=user_data["email"],
            password=hashed_password,
            is_company=True,
            is_super_admin=False,
            otp=otp,
            otp_expiry=datetime.utcnow() + timedelta(minutes=10),
            otp_verified=False
            
                            )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        
        
        log_user_activity(
        db=db,
        request=request,
        action_msg=ToastMessageKeys.SIGNUP_SUCCESS_EMAIL_VERIFY,
        currect_user={
            "id": new_user.id,
            "name": new_user.name,
            "email": new_user.email
            }
            )
        
        
        await send_email_verify_otp(new_user.email, otp)
   
        return JSONResponse(
            
            status_code=201,
            content={
                
                "success": True,
                "message": ToastMessageKeys.SIGNUP_SUCCESS_EMAIL_VERIFY,
    
                "user": {
                "id": new_user.id,
                "name": new_user.name,
                "email": new_user.email
                }
            }
        )

    except HTTPException:
        raise
    except Exception as e:
        log_user_activity(
                db=db,
                request=request,
                action_msg=ToastMessageKeys.INTERNAL_SERVER_ERROR,
                currect_user=None
            )
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=ToastMessageKeys.INTERNAL_SERVER_ERROR
        )

#----------------login user-------------
async def login_user(user_data,db,request):
    try:
        user=db.query(UserModel).filter(UserModel.email == user_data.email).first()
        
        if not user:
            log_user_activity(
                db=db,
                request=request,
                action_msg=toast("USER_ROLE_NOT_FOUND",user),
                currect_user=None
            )
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=toast("USER_ROLE_NOT_FOUND",user)
            )
            

        if not user.otp_verified:
            log_user_activity(
                db=db,
                request=request,
                action_msg=toast("EMAIL_NOT_VERIFIED",user),
                currect_user={
                    "id":user.id,
                    "name":user.name,
                    "email":user.email
                }
            )
            otp=str(random.randint(100000, 999999))
            user.otp=otp
            user.otp_expiry = datetime.utcnow() + timedelta(minutes=10)
            user.otp_verified = False
            db.commit()
            await send_email_verify_otp(user.email, otp)
            
            raise HTTPException(
            status_code=403,
            detail=toast("EMAIL_NOT_VERIFIED",user)
        )
        

        if not verify_password(user_data.password,user.password):
            log_user_activity(
                db=db,
                request=request,
                action_msg=toast("PASSWORD_NOT_MATCH",user),
                currect_user={
                    "id":user.id,
                    "name":user.name,
                    "email":user.email
                }
            )
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=toast("PASSWORD_NOT_MATCH",user)
            )
        if user.is_archived:
            raise HTTPException(
            status_code=423,
            detail="Your account has been archived. Please contact admin."
        )
        
        token_data=create_access_token(
            data={
                'sub':str(user.id),
                "is_super_admin":user.is_super_admin,
                "is_company":user.is_company,
                "company_id":user.company_id
    
                  }
            )
        user.is_active=True
        user.last_login_at = datetime.utcnow()
        user.last_logout_at = None
      
        request.state.user={
            "id": user.id,
            "name": user.name,
            "email": user.email
        }
#-----------------Fetch roles---------------
        role_rows=db.query(UserRole).filter(UserRole.user_id == user.id).all()
        
        role_ids=[r.role_id for r in role_rows]
        print('roles_ids')
        print(role_ids)
        roles=[]
        if role_ids:
            roles=[r.name for r in db.query(Role).filter(Role.id.in_(role_ids)).all()]
            
#-----------------fetch permission-----------
        perm_ids=[]
        for rid in role_ids:
            rp_rows=db.query(RolePermission).filter(RolePermission.role_id == rid).all()
                
            perm_ids += [rp.permission_id for rp in rp_rows]
        perm_ids=list(set(perm_ids))
       
        
        permissions=[]
        if perm_ids:
            permissions=[p.name for p in db.query(permission).filter(permission.id.in_(perm_ids)).all()]
        
        print(token_data)
        db.commit()
       
        log_user_activity(
            db=db,
            request=request,
            action_msg=toast("LOGIN_SUCCESS",user),
            currect_user={
                "id": user.id,
                "name": user.name,
                "email": user.email
            }
        )
        
        return JSONResponse(
            
        status_code=200,
        content={
                "success": True,
                "message": toast("LOGIN_SUCCESS",user),
                "access_token": token_data["access_token"],
                # "expires_at" :token_data["expires_at"],
                "user": {
        "lang":user.lang,
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "roles":roles,
        "permissions":permissions,
        "is_super_admin":user.is_super_admin,
        "is_company":user.is_company,
        
        
        
  
        }
        })
    except HTTPException:
        raise
    except HTTPException as e:
        print("error during login", e)
        log_user_activity(
                db=db,
                request=request,
                action_msg=toast("INTERNAL_SERVER_ERROR",user),
                currect_user={
                "id": user.id,
                "name": user.name,
                "email": user.email
            }
            )
        
        raise HTTPException(
            
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=toast("INTERNAL_SERVER_ERROR",user)
        )    

    
#---------------------get users----------------
async def get_all_users(db,current_user):
    try:
        
        if not(current_user.is_company or current_user.is_super_admin):
            raise HTTPException(403, "Access denied")
        if current_user.is_super_admin:
            users=db.query(UserModel).all()
        else:
            users=db.query(UserModel).filter(UserModel.is_company == current_user.id).all()
            
        
        return{
            "success":True,
             "data": [
                {
                    "id": u.id,
                    "name": u.name,
                    "email": u.email,
                    "role_name":db.query(Role).filter(Role.id == u.id).first().name,
                    "created_at": u.created_at
                
                    
                }
                for u in users
            ]
        }
    except HTTPException:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="internal server error"
        )
        
#----------------one user --------------
async def get_one_user(user_id,db):
    try: 
        user=db.query(UserModel).filter(UserModel.id == user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=ToastMessageKeys.USER_NOT_FOUND
            )
        return user
    except HTTPException:
        raise
    except HTTPException:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=ToastMessageKeys.INTERNAL_SERVER_ERROR
        )
        
async def Logout_user(current_user:UserModel,db:Session,request):
   
    current_user.is_active = False
    current_user.last_logout_at = datetime.utcnow()
    db.commit()
    db.refresh(current_user)
    log_user_activity(
                db=db,
                request=request,
                action_msg=ToastMessageKeys.LOGOUT_USER,
                currect_user={
                    "id":current_user.id,
                    "name":current_user.name,
                    "email":current_user.email
                }
            )
    
    return {
        "success": True,
        "message": ToastMessageKeys.LOGOUT_USER,
        "user": {
            "id": current_user.id,
            "is_active": current_user.is_active,
            "last_logout_at": current_user.last_logout_at
        }
    }
    
async def change_password(payload,db,currecnt_user):
    try:
        user=db.query(UserModel).filter(UserModel.id == currecnt_user["id"]).first()
        if not user:
            raise HTTPException(status_code=404, detail=ToastMessageKeys.USER_NOT_FOUND)
        if not verify_password(payload.old_password,user.password):
            raise HTTPException(status_code=400, detail=ToastMessageKeys.OLD_PASSWORD_INCORECT)
        
        hashed_new_password=get_password_hash(payload.new_password)
        user.password=hashed_new_password
        db.commit()
    except HTTPException:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=ToastMessageKeys.INTERNAL_SERVER_ERROR
        )
    

async def get_profile(current_user, db):
    try:
        user = db.query(UserModel).filter(UserModel.id == current_user.id).first()

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=toast("USER_NOT_FOUND",user)
            )

        return {
            "success": True,
            "user": {
                "id": user.id,
                "name": user.name,
                "email": user.email,
               
            }
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=toast("INTERNAL_SERVER_ERROR",user)
        )
        
        
async def delete_user(user_id,db):
    user=db.query(UserModel).filter(UserModel.id == user_id).first()
    
    if not user:
        
        raise HTTPException(404,ToastMessageKeys.USER_NOT_FOUND)
    

    db.delete(user)
    db.commit()
    return{
        "success":True,
        "message":ToastMessageKeys.DELETE_USER
    }
    
    
    
async def update_user_language(lang:str,current_user,db):
    db.refresh(current_user)

    # old_lang = current_user.lang or "en"

    current_user.lang = lang
    db.commit()
    db.refresh(current_user)

    return {
        "success":True,
        "message":get_toast_message("LANGUAGE_UPDATED",lang)
    }
    
    
async def archive_user_controller(user_id,db):
    
    
    user=db.query(UserModel).filter(UserModel.id == user_id).first()
    
    user.is_active=False
    
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    if user.is_archived:
        raise HTTPException(status_code=400, detail="User is already archived")
    
    
    user.is_archived=True
    user.archived_at=utc_now()
    db.commit()
    db.refresh(user)
    return user


async def restore_user_controller(user_id,db):
    user=db.query(UserModel).filter(UserModel.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    if not user.is_archived:
        raise HTTPException(status_code=400, detail="User is not archived")
    
    user.is_archived=False
    user.archived_at=None
    db.commit()
    db.refresh(user)
    return user


async def trash_user(user_id,db):
    user=db.query(UserModel).filter(UserModel.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404,detail="User Not found")
    if user.trash:
        raise HTTPException(status_code=400, detail="User already trash")
    
    user.trash=True
    user.trash_at=utc_now()
    db.commit()
    db.refresh(user)
    return user

async def restore_trash_user(user_id,db):
    user=db.query(UserModel).filter(UserModel.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404,detail="User Not found")
    if not user.trash:
        raise HTTPException(status_code=400, detail="User is not trash")
    
    user.trash=False
    user.trash_at=None
    db.commit()
    db.refresh(user)
    return user        
    
    
async def get_trash_user(db,current_user):
    try:
        if not(current_user.is_company or current_user.is_super_admin):
            raise HTTPException(403, "Access denied")
        
        if current_user.is_super_admin:
            trash=db.query(UserModel).filter(UserModel.trash == True).all()
        else:
            trash=db.query(UserModel).filter(UserModel.trash == True, 
                                             UserModel.company_id == current_user.id).all()
    
        result=[]
        
        for user in trash:
            roles=(
                db.query(Role).join(UserRole,Role.id == UserRole.role_id).filter(UserRole.user_id == user.id)
            )
            
            result.append(
                {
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
            
        }
            )
        return{
            "success":True,
            "data":result
        }
            
    
    
    
            
            
        
    except HTTPException:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="internal server error"
            
        )
    
    