from datetime import datetime , timedelta
import random
from fastapi_mail import FastMail , MessageSchema

from fastapi import Depends, HTTPException
from config.email_config import conf
from models.UserModel import UserModel
from auth.database import get_db
from utils.activity_logger import log_user_activity
from ToastKeys.ToastMessageKeys import ToastMessageKeys


async def send_forgot_otp_controller(email,db,request):
    user=db.query(UserModel).filter(UserModel.email == email).first()
   
    
    
    if not user:
        log_user_activity(          
            db=db,
            request=request,
            action_msg=ToastMessageKeys.EMAIL_NOT_REGISTERED,
            currect_user=None
        )
        raise HTTPException(status_code=404, detail=ToastMessageKeys.EMAIL_NOT_REGISTERED)
    otp=str(random.randint(100000,999999))
    
    expiry_seconds=1*60
    
    user.otp=otp
    user.otp_expiry=datetime.utcnow()+timedelta(seconds=expiry_seconds)
    user.otp_verified = False
    db.commit()
    
    message = MessageSchema(
        subject="Your Password Reset OTP",
        recipients=[email],
        body=f"Your OTP for resetting password is: {otp}. It expires in 10 minutes.",
        subtype="plain"
    )
    
    fm=FastMail(conf)
    
    await fm.send_message(message)
    
    return {
        "success":True,
        "message": ToastMessageKeys.OTP_SENT,
        "expires_in":expiry_seconds
    }
    
from utils.hash_utils import get_password_hash




async def verify_otp_controller(payload,db=Depends(get_db)):
    email = payload.email
    otp = payload.otp
  
    user = db.query(UserModel).filter(UserModel.email == email).first()

    if not user:
        raise HTTPException(status_code=404, detail=ToastMessageKeys.USER_NOT_FOUND)

    # Check OTP
    if user.otp != otp:
        raise HTTPException(status_code=400, detail=ToastMessageKeys.INVALID_OTP)

    # Check expiry
    if datetime.utcnow() > user.otp_expiry:
        raise HTTPException(status_code=400, detail=ToastMessageKeys.OTP_EXPIRED)
    user.otp_verified=True
    db.commit()
    
    return {
        "success": True,
        "message": ToastMessageKeys.PASSWORD_RESET
    }

async def setNewPassword(payload,db):
    email=payload.email
    new_password=payload.new_password
    confirm_password=payload.confirm_password
    
    user=db.query(UserModel).filter(UserModel.email == email).first()
    
    if not user:
        raise HTTPException(status_code=400, detail=ToastMessageKeys.USER_NOT_FOUND)
    if not user.otp_verified:
        raise HTTPException(status_code=400, detail=ToastMessageKeys.OTP_NOT_VERIFIED)
    
    if new_password != confirm_password:
        raise HTTPException(status_code=400, detail=ToastMessageKeys.WRONG_PASSWORD)
    
    user.password=get_password_hash(new_password)
    
    user.otp=None
    user.otp_expiry=None
    user.otp_verified = False
    db.commit()
    return{
        "success":True,
        "message":ToastMessageKeys.PASSWORD_RESET
    }