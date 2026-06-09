from datetime import datetime , timedelta
from typing import Optional
import os
from jose import jwt,JWTError
from fastapi import HTTPException, status


SECRET_KEY="qwertyuiop54321dcvbnm"
ALGORITHM="HS256"

ACCESS_TOKEN_EXPIRE=10

def create_access_token(data:dict ,expire_delta:Optional[timedelta]=None):
    try:
        to_encode=data.copy()
        expire=datetime.utcnow()+(expire_delta or timedelta(days=ACCESS_TOKEN_EXPIRE))
        print('expiration time', expire)
        to_encode.update({"exp":expire})
        
        token=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
        
        return {
            
            "access_token":token,
            "expires_at":int(expire.timestamp()*1000)
                }
    
    
    except Exception as e:
        print(e)
        
        
        
def decode_access_token(token:str):
    try:
        decode_token=jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return decode_token
    except JWTError:
        raise HTTPException(
             status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token expired or invalid"
        )