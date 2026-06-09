from sqlalchemy import (
    String, Integer, Column, Date, DateTime, ForeignKey,Float
)
from sqlalchemy.orm import relationship
from datetime import datetime
from auth.database import Base


class ProfessionalExperience(Base):
    __tablename__ = "employee_professional_experience"

    id = Column(Integer, primary_key=True)

    # 🔹 Experience must exist
    total_experience_year = Column(Float, nullable=False)

    # 🔹 Enum-like values: junior / mid / senior
    skill_level = Column(String(20), nullable=False)

    # 🔹 Main domain must exist
    primary_skill = Column(String(50), nullable=False)

 

    # 🔹 Can be long text
    current_responsibility = Column(String(500), nullable=False)

    # 🔹 Only for probation employees
    probation_period_months = Column(Integer, nullable=True)

    # 🔹 Only after confirmation
    confirmation_date = Column(Date, nullable=True)

    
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