from utils.utils_token import create_access_token
from utils.jwt_utils import get_currect_user
from fastapi import Depends
from utils.activity_logger import log_user_activity

async def refresh_token_controller(current_user,db,request):
    
   
    token_data=create_access_token(data={
                'sub':str(current_user.id),
                "is_super_admin":current_user.is_super_admin,
                "is_company":current_user.is_company,
                "company_id":current_user.company_id
    
                  })
    
    
    log_user_activity(
                db=db,
                request=request,
                action_msg="Token refresh",
                currect_user={
                    "id":current_user.id,
                    "name":current_user.name,
                    "email":current_user.email
                }
            )
    return{
        "success":True,
        "access_token":token_data["access_token"],
        "expires_at":token_data["expires_at"]
    }