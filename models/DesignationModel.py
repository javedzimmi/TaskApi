from sqlalchemy import Column,Integer,String,DateTime,ForeignKey,Boolean
from auth.database import Base
from sqlalchemy.orm import relationship
from datetime import datetime

class Designation(Base):
    
    __tablename__="designations"
    
    
    
    id=Column(Integer, primary_key=True)
    name=Column(String,nullable=False)
    
    company_id=Column(Integer,ForeignKey("user.id"))
    
    created_at = Column(
        DateTime(timezone=True),
        default=datetime.utcnow,
        nullable=False
    )

    updated_at = Column(
        DateTime(timezone=True),
      
        onupdate=datetime.utcnow,
        nullable=True
    )
    
    status=Column(Boolean,default=False)
    
    created_by = Column(Integer, ForeignKey("user.id"), nullable=True)
    updated_by = Column(Integer, ForeignKey("user.id"), nullable=True)
    
    creator = relationship(
        "UserModel",
        foreign_keys=[created_by],
        lazy="joined"
    )

    updater = relationship(
        "UserModel",
        foreign_keys=[updated_by],
        lazy="joined"
    )
    