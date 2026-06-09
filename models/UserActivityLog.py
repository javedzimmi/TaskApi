from sqlalchemy import Column,String,Integer,DateTime
from datetime import datetime
from auth.database import Base

class UserActivityLog(Base):
    __tablename__="user_activity_logs"
    id =Column(Integer,primary_key=True)
    user_id = Column(Integer, nullable=True)
    name=Column(String(100),nullable=True)
    email=Column(String(150),nullable=True)
    
    ip_address=Column(String(50),nullable=False)
    action_url=Column(String(255),nullable=False)
    action_msg=Column(String(255),nullable=False)
    
    state=Column(String(100),nullable=False)
    city=Column(String(100),nullable=False)
    country=Column(String(100),nullable=False)
    
    browser=Column(String(150),nullable=False)
    device=Column(String(50),nullable=False)
    timezone=Column(String(50),nullable=False)
    
    created_at=Column(DateTime,default=datetime.utcnow())
    