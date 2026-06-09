from sqlalchemy import (
    String, Integer, Column, Date, DateTime, ForeignKey
)
from sqlalchemy.orm import relationship
from datetime import datetime
from auth.database import Base


class EmployeePersonalInfo(Base):
    __tablename__ = "employee_personal_info"

    id = Column(Integer, primary_key=True)

    gender = Column(String(10), nullable=False)
    dob = Column(Date, nullable=False)
    mobile_number = Column(String(15), nullable=False)
        
    personal_email = Column(String(100), nullable=True)
    emergency_contact = Column(String(15), nullable=True)

    blood_group = Column(String(10), nullable=True)
    marital_status = Column(String(20), nullable=True)

    current_address = Column(String(255), nullable=False)
    city = Column(String(50), nullable=False)
    state = Column(String(50), nullable=False)
    pin_code = Column(String(10), nullable=False)
    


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
