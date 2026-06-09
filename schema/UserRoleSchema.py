from pydantic import BaseModel
# from typing import List


class AssignRoleSchema(BaseModel):
        role_id:int
        

class UpdateRoleSchema(BaseModel):
        role_id:int 