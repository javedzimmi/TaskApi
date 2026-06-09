from fastapi import FastAPI
from auth.database import engine
from models.UserModel import Base

from starlette.middleware.sessions import SessionMiddleware

from fastapi.middleware.cors import CORSMiddleware




from routes.UserRoute import router as user_router
from routes.taskRoute.TaskRoute import router as task_router

from routes.PermissionRoute import router as permission_router

from routes.RolePemissionRoute import router as role_permission

from routes.emp_route.EmployeeRoute import router as emp_router

from routes.UserRoleRoute import router as user_role_router

from routes.DesignationRoute import router as designation_router


app = FastAPI()

Base.metadata.create_all(bind=engine)
    

app.add_middleware(
    CORSMiddleware,
    
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 🟢 Session middleware SAFE configuration
app.add_middleware(
    SessionMiddleware,
    secret_key="secret_key_here",
    same_site="lax",
    https_only=False
)

# Routes
app.include_router(user_router, prefix="/api", tags=["user router"])

app.include_router(task_router, prefix="/api/task", tags=["task router"])

app.include_router(permission_router,prefix="/api/permission",tags=["permission router"])

app.include_router(role_permission,prefix="/api/role-permission",tags=["role-permission router"])

app.include_router(user_role_router,prefix="/api/user_role" , tags=["user-role router"])

app.include_router(designation_router,prefix="/api/designation",tags=["designation-router"])

app.include_router(emp_router,prefix="/api/employee",tags=["employee-router"])