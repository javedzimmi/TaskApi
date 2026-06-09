from models.TaskModel import TaskModel
from fastapi import HTTPException,status
from fastapi.responses import JSONResponse

async def create_task(payload,db):
    try:
        
        task=TaskModel(
        user_id=payload.user_id,
        description=payload.description,
        start_date=payload.start_date,
        end_date=payload.end_date,
        
        )
        db.add(task)
        db.commit()
        db.refresh(task)
        return JSONResponse(
            status_code=201,
            content={
                "success":True,
                "message":"Task Created Successfull"
            }
        )
    except HTTPException:
        raise
    
    except HTTPException:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail="internal server error")   
    