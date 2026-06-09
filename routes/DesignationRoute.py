from fastapi import APIRouter,Depends,Request
from sqlalchemy.orm import Session
from auth.database import get_db
from utils.jwt_utils import get_currect_user

from schema.DesignationSchema import designationCreate ,designationUpdate
from controllers.DesignationController import (
    create_designation_controller,
    get_designation,
    update_designation,
    delete_designation,
    designation_active,
    designation_inActive,
    get_active_designation
    
)


router=APIRouter()

@router.post("/create")
async def create_designation(payload:designationCreate,db:Session=Depends(get_db),current_user = Depends(get_currect_user)):
    return await create_designation_controller(payload,db,current_user)

@router.get("/get")
async def get_all_designation(db:Session=Depends(get_db),current_user=Depends(get_currect_user)):
    return await get_designation(db,current_user)

@router.get("/active")
async def get_all_active_designation(db:Session=Depends(get_db),current_user=Depends(get_currect_user)):
    return await get_active_designation(db,current_user)

@router.put("/update/{desi_id}",response_model=None)
async def designation_update(desi_id:int,payload:designationUpdate,db:Session=Depends(get_db),current_user = Depends(get_currect_user)):
    return await update_designation(desi_id,payload,db,current_user)

@router.delete("/delete/{desi_id}")
async def designation_delete(desi_id:int ,db:Session=Depends(get_db),current_user=Depends(get_currect_user)):
    return await delete_designation(desi_id,db,current_user)

@router.put("/active/designation/{de_id}")
async def active_designation(de_id,db:Session=Depends(get_db),current_user=Depends(get_currect_user)):
    return await designation_active(de_id,db,current_user)

@router.put("/inactive/designation/{de_id}")
async def inactive_designation(de_id,db:Session=Depends(get_db),current_user=Depends(get_currect_user)):
    return await designation_inActive(de_id,db,current_user)
