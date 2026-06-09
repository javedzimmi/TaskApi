
from fastapi import HTTPException

from models.DesignationModel import Designation
from fastapi import HTTPException,status
from sqlalchemy.exc import SQLAlchemyError
from ToastKeys.ToastMessageKeys import ToastMessageKeys


async def create_designation_controller(payload,db,current_user):
    try:
        if not(current_user.is_super_admin or current_user.is_company):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            details=ToastMessageKeys.ACCESS_DENIED)
        designation_name = payload.name.strip()
        company_id= None if current_user.is_super_admin else current_user.id
        
        existing_designation=db.query(Designation).filter(Designation.name == designation_name,Designation.company_id == company_id).first()
        
        if existing_designation:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                                detail=ToastMessageKeys.DESIGNATION_ALREADY_EXISTS)
        
        new_designation=Designation(
            name=payload.name,
            company_id=company_id,
            created_by=current_user.id,
            status=True
        )
        db.add(new_designation)
        db.commit()
        db.refresh(new_designation)
        return{
             "sussecc":True,
             "message":ToastMessageKeys.DESIGNATION_CREATED_SUCCESSFULLY 
        }
           
    except HTTPException:
        raise

    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=ToastMessageKeys.INTERNAL_SERVER_ERROR
        )

    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=ToastMessageKeys.INTERNAL_SERVER_ERROR
        )
        
async def get_designation(db,current_user,):
    try:
        if not(current_user.is_super_admin or current_user.is_company):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            details=ToastMessageKeys.ACCESS_DENIED)
        
        if current_user.is_super_admin:
            designation=db.query(Designation).all()
            total=db.query(Designation).count()
            
        else:
            designation=db.query(Designation).filter(Designation.company_id == current_user.id).all()
            total=db.query(Designation).filter(Designation.company_id == current_user.id).count()
            
        return{
            "success":True,
            "total":total,
            "data":[{
                "id":d.id,
                "name":d.name,
                "created_at":d.created_at,
                "updated_at":d.updated_at,
                "created_by":d.created_by,
                "created_by_name":d.creator.name if d.creator else None,
                "updated_by":d.updated_by,
                "updated_by_name":d.updater.name if d.updater else None,
                "status":d.status
            }
        for d in designation
        ]
        }
    except HTTPException:
        raise
    except:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=ToastMessageKeys.INTERNAL_SERVER_ERROR
        )
        
async def update_designation(desi_id,payload,db,current_user):
    try:
        if not (current_user.is_super_admin or current_user.is_company):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            details=ToastMessageKeys.ACCESS_DENIED)
        company_id = None if current_user.is_super_admin else current_user.id
        
        query=db.query(Designation).filter(Designation.id == desi_id)
        
        if not current_user.is_super_admin:
            query=query.filter(Designation.company_id == company_id)
            
        designation=query.first()
        
        
        if not designation:
            raise HTTPException(
                status_code=404,
                detail=ToastMessageKeys.DESIGNATION_NOT_FOUND
            )
        
        new_name=payload.name.strip()
        
        duplicate=(db.query(Designation).filter(Designation.name == new_name, Designation.company_id == company_id , Designation.id != desi_id)).first()
        
        if duplicate:
            raise HTTPException(
                status_code=400,
                detail=ToastMessageKeys.DESIGNATION_ALREADY_EXISTS
            )
            
        designation.name= new_name
        designation.updated_by = current_user.id
        db.commit()
        db.refresh(designation)
        
        return {
            "success": True,
            "message": ToastMessageKeys.DESIGNATION_UPDATED_SUCCESSFULLY,
            "data": designation
        }
        
    except HTTPException:
        raise
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=ToastMessageKeys.INTERNAL_SERVER_ERROR
        )
    except:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=ToastMessageKeys.INTERNAL_SERVER_ERROR
        )
        
async def delete_designation(desi_id,db,current_user):
    try:
        if not(current_user.is_super_admin or current_user.is_company):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            details=ToastMessageKeys.ACCESS_DENIED)
        query=db.query(Designation).filter(Designation.id == desi_id)
        
        if not current_user.is_super_admin:
            query=query.filter(Designation.company_id == current_user.id)
        designation=query.first()
        
        if not designation:
            raise HTTPException(404,ToastMessageKeys.DESIGNATION_NOT_FOUND)
        
        
        db.delete(designation)
        db.commit()
        
        return {
            "success": True,
            "message": ToastMessageKeys.DESIGNATION_DELETED_SUCCESSFULLY
        }
    
    
    except HTTPException:
        raise

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=ToastMessageKeys.INTERNAL_SERVER_ERROR
        )

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=ToastMessageKeys.INTERNAL_SERVER_ERROR
        )

async def get_active_designation(db,current_user,):
    try:
        if not(current_user.is_super_admin or current_user.is_company):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            details=ToastMessageKeys.ACCESS_DENIED)
        
        if current_user.is_super_admin:
            designation=db.query(Designation).all()
        else:
            designation=db.query(Designation).filter(Designation.company_id == current_user.id, Designation.status == True).all()
        return{
            "success":True,
            "data":[{
                "id":d.id,
                "name":d.name,
                "created_at":d.created_at,
                "updated_at":d.updated_at,
                "created_by":d.created_by,
                "created_by_name":d.creator.name if d.creator else None,
                "updated_by":d.updated_by,
                "updated_by_name":d.updater.name if d.updater else None
            }
        for d in designation
        ]
        }
    except HTTPException:
        raise
    except:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=ToastMessageKeys.INTERNAL_SERVER_ERROR
        )
        
async def designation_active(de_id,db,current_user):
    try:
        if not(current_user.is_super_admin or current_user.is_company):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            details=ToastMessageKeys.ACCESS_DENIED)
        
        designation=db.query(Designation).filter(Designation.id == de_id).first()
        if not designation:
            raise HTTPException(
                status_code=404,
                detail="Designation not found"
            )
        
        designation.status=True
        db.commit()
        db.refresh(designation)
        return {"success": True, "message": "Designation Deactivated"}
        
    except HTTPException:
        raise
    
    except Exception:
        raise HTTPException(
            status_code=500,
            detail=ToastMessageKeys.INTERNAL_SERVER_ERROR
        )
        
async def designation_inActive(de_id, db, current_user):
    try:
        if not (current_user.is_super_admin or current_user.is_company):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=ToastMessageKeys.ACCESS_DENIED
            )

        designation = db.query(Designation).filter(
            Designation.id == de_id
        ).first()

        if not designation:
            raise HTTPException(
                status_code=404,
                detail="Designation not found"
            )

        designation.status = False
        db.commit()
        db.refresh(designation)

        return {"success": True, "message": "Designation Deactivated"}

    except HTTPException:
        raise
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=ToastMessageKeys.INTERNAL_SERVER_ERROR
        )
