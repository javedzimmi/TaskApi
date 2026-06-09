from sqlalchemy import Column, Integer ,ForeignKey,DateTime,func
from auth.database import Base

class RolePermission(Base):
    __tablename__="role_permission"
    id=Column(Integer, primary_key=True)
    role_id=Column(Integer,ForeignKey("roles.id"))
    permission_id=Column(Integer,ForeignKey("permissions.id"))
    
    company_id=Column(Integer,ForeignKey("user.id"))
    
    
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    # updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())
    # updated_at=Column(DateTime(timezone=True),onupdate=func.now())
    updated_at = Column(DateTime(timezone=True),nullable=True,onupdate=func.now())
    
    
