from sqlalchemy import Column,Integer,String, Boolean,DateTime,ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime,timezone


from auth.database import Base
def utc_now():
    # ✅ always returns fresh UTC time (naive)
    return datetime.utcnow()


class UserModel(Base):
    __tablename__="user"
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(50))
    email=Column(String(100))
    password=Column(String(1000))
    
    employee_id=Column(Integer,nullable=True)
    
    is_active=Column(Boolean,default=False)
    
    trash=Column(Boolean,default=False)
    trash_at=Column(DateTime(timezone=True),nullable=True)
    
    last_login_at = Column(DateTime, nullable=True)
    last_logout_at = Column(DateTime, nullable=True)
    
    is_company=Column(Boolean,default=False)
    
    is_super_admin=Column(Boolean,default=False)
    
    company_id =Column(Integer,ForeignKey("user.id"),nullable=True)
    
    created_at = Column(
        DateTime(timezone=True),
        default=utc_now,
        nullable=False
    )

    updated_at = Column(
        DateTime(timezone=True),
        onupdate=utc_now,
        nullable=True
    )

    # ✅ FK to user table
    created_by = Column(Integer, ForeignKey("user.id"), nullable=True)
    updated_by = Column(Integer, ForeignKey("user.id"), nullable=True)

    # ✅ Relationships
    creator = relationship(
        "UserModel",
        foreign_keys=[created_by],
        remote_side=[id], 
        lazy="joined"
    )

    updater = relationship(
        "UserModel",
        foreign_keys=[updated_by],
        remote_side=[id], 
        lazy="joined"
    )
    
   
    lang = Column(String(10), default="en")
    is_archived=Column(Boolean, default=False)
    
    archived_at=Column(DateTime(timezone=True),nullable=True)
    
    otp = Column(String, nullable=True)
    otp_expiry = Column(DateTime, nullable=True)
    otp_verified = Column(Boolean, default=False)