from sqlalchemy import Column,Integer,String, ForeignKey, DateTime,func
from auth.database import Base
class UserRole(Base):
    __tablename__="user-role"
    id=Column(Integer,primary_key=True)
    user_id=Column(Integer,ForeignKey("user.id"))
    role_id = Column(Integer, ForeignKey("roles.id"))
    
  
    
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    # updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())
    updated_at=Column(DateTime(timezone=True),onupdate=func.now())
    