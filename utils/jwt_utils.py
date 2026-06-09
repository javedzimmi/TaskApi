from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError
from utils.utils_token import decode_access_token
from sqlalchemy.orm import Session
from auth.database import get_db
from models.UserModel import UserModel
oauth2_schema = OAuth2PasswordBearer(tokenUrl="/api/login_user")



def get_currect_user(token: str = Depends(oauth2_schema),db:Session=Depends(get_db)):
    print("recived token",token)
    try:
        payload = decode_access_token(token)
      

        if not payload:
            raise HTTPException(status_code=401, detail="Invalid token")
        
        user_id = payload.get("sub")
        
        if not user_id:
            raise HTTPException(status_code=401, detail="Invalid token")
        user_id = int(user_id)
        
        user=db.query(UserModel).filter(UserModel.id == user_id).first()
        
        if not user :
            raise HTTPException(status_code=401, detail="User not found")

      
        return user

    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")