from fastapi import APIRouter,Depends,Request,HTTPException
from sqlalchemy.orm import Session
from auth.database import get_db
from typing import List
from controllers.RefreshTokenController import refresh_token_controller
from utils.message_helper import get_toast_message
from fastapi import Header
from models.UserModel import UserModel

from controllers.UserControler import(
    sign_up_user,
    get_all_users,
    get_one_user,
    login_user,
    Logout_user,
    change_password,
    get_profile,
    delete_user,
    verify_email_controller,
    update_user_language,
    archive_user_controller,
    restore_user_controller,
    trash_user,
    restore_trash_user,
    get_trash_user
    
)

from controllers.ForgotPassword import(
    send_forgot_otp_controller,
    verify_otp_controller,
    setNewPassword
    
)
from schema.UserSchema import UserCreate, UserResponse, resetPasswordSchema,ForgotSchema,SetPassword,VerifyEmailSchema
from schema.LoginSchema import UserLogin,LoginResponse
from schema.ChangePasswordSchema import ChangePasswordSchema
from utils.jwt_utils import get_currect_user

router=APIRouter()



@router.post('/sign_up',response_model=UserResponse)
async def create_user(user:UserCreate,request:Request,db:Session=Depends(get_db)):
    return await sign_up_user(user.dict(),db,request)

@router.post("/login_user",response_model=LoginResponse)
async def login(user:UserLogin,request:Request,db:Session=Depends(get_db)):
    return await login_user(user,db,request)

@router.post("/verify-email")
async def verify_email(payload:VerifyEmailSchema,request:Request,db:Session=Depends(get_db)):
    return await verify_email_controller(payload,db,request)


@router.get("/users")
async def get_users(request:Request,db:Session=Depends(get_db),currecnt_user=Depends(get_currect_user)):
    return await get_all_users(db,request,currecnt_user)

@router.get("/one-user/{user_id}",response_model=UserResponse)
async def get_one(user_id:int,db:Session=Depends(get_db)):
    return await get_one_user(user_id,db)

@router.post("/logout")
async def logout(request:Request,db:Session=Depends(get_db),current_user=Depends(get_currect_user)):
    return await Logout_user(current_user,db,request)


# @router.post("/chnage-password")
# async def changePassword(payload:ChangePasswordSchema,db:Session=Depends(get_db),currecnt_user:dict=Depends(get_currect_user)):
#     return await change_password(payload,db,currecnt_user)
@router.post("/chnage-password")
async def changePassword(
    payload: ChangePasswordSchema,
    request:Request,
    db: Session = Depends(get_db),
    currecnt_user: dict = Depends(get_currect_user)
):
    return await change_password(payload, db, currecnt_user,request)

@router.get("/profile")
async def profile(currect_user:dict=Depends(get_currect_user), db:Session=Depends(get_db)):
    return await get_profile(currect_user,db)

@router.post("/forgot_password")
async def forgot(payload:ForgotSchema,request:Request, db:Session=Depends(get_db)):
    return await send_forgot_otp_controller(payload.email,db,request)

@router.post("/reset_password")
async def reset_password_route(payload:resetPasswordSchema,request:Request, db:Session=Depends(get_db)):
    return await verify_otp_controller(payload,db,request)

@router.post("/set_password")
async def reset_password_route(payload:SetPassword,request:Request, db:Session=Depends(get_db)):
    return await setNewPassword(payload,db,request)

@router.delete("/delete-user")
async def user_delete(request:Request,user_id:int , db:Session=Depends(get_db)):
    return await delete_user(user_id,db,request)

@router.post("/refresh")
async def refresh_token(request:Request,current_user:dict=Depends(get_currect_user),db:Session=Depends(get_db)):
    return await refresh_token_controller(current_user,db,request)

@router.post("/update-language")
async def update_language(lang:str,current_user:UserModel=Depends(get_currect_user),db:Session=Depends(get_db)):
    return await update_user_language(lang,current_user,db)

@router.put("/{user_id}/archive")
async def archive_user(user_id:int, db:Session=Depends(get_db)):
    return await archive_user_controller(user_id,db)

@router.put("/{user_id}/restore")
async def archive_user(user_id:int, db:Session=Depends(get_db)):
    return await restore_user_controller(user_id,db)

@router.put("/tarsh_user/{user_id}")
async def user_trash(user_id:int,db:Session=Depends(get_db)):
    return await trash_user(user_id,db)

@router.put("/restore_trash_user/{user_id}")
async def user_trash_restore(user_id:int, db:Session=Depends(get_db)):
    return await restore_trash_user(user_id,db)
    
@router.get("/trash_user")
async def trash_users(db:Session=Depends(get_db),current_user:UserModel=Depends(get_currect_user)):
    return await get_trash_user(db,current_user)