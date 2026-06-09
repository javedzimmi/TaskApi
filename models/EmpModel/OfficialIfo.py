from sqlalchemy import (
    String, Integer, Column, Date, DateTime, ForeignKey
)
from sqlalchemy.orm import relationship
from datetime import datetime
from auth.database import Base

class EmployeeOfficialInfo(Base):
    __tablename__="employee_official_info"
    id=Column(Integer,primary_key=True)
    joining_date = Column(Date, nullable=False)
    
    employment_type = Column(String(50),nullable=False)
   
    work_location = Column(String(100),nullable=False)
    
    shift = Column(String(50),nullable=True)
    
    created_at = Column(
        DateTime(timezone=True),
        default=datetime.utcnow,
        nullable=False
    )

    updated_at = Column(
        DateTime(timezone=True),
        onupdate=datetime.utcnow
    )

    # ✅ FK to user table (who created / updated)
    created_by = Column(Integer, ForeignKey("user.id"), nullable=True)
    updated_by = Column(Integer, ForeignKey("user.id"), nullable=True)

    # ✅ relationships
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
    
    