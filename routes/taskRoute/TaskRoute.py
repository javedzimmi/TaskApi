
from fastapi import APIRouter,Depends,Request
from sqlalchemy.orm import Session
from auth.database import get_db
from controllers.TaskController.CreateTaskController import(
    create_task
)
from schema.TaskSchema.TaskSchema import TaskBase,TaskResponse

router=APIRouter()

@router.post("/task_create",response_model=TaskResponse)
async def CreateTask(payload:TaskBase,db:Session=Depends(get_db)):
    return await create_task(payload,db)
