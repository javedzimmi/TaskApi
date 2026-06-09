from sqlalchemy import (
    Column, Integer, String, Boolean,
    DateTime, ForeignKey
)
from sqlalchemy.orm import relationship
from datetime import datetime
from auth.database import Base


class EmployeePersonalDocument(Base):
    __tablename__ = "employee_personal_documents"

    id = Column(Integer, primary_key=True)

    # Aadhaar / PAN / Resume / Offer Letter
    document_type = Column(String(50), nullable=False)

    # Stored file path or URL (PDF / JPG / PNG)
    document_file = Column(String(255), nullable=False)

    # Optional (PAN / Aadhaar number)
    document_number = Column(String(100), nullable=True)


    created_at = Column(
        DateTime(timezone=True),
        default=datetime.utcnow,
        nullable=False
    )

    updated_at = Column(
        DateTime(timezone=True),
        onupdate=datetime.utcnow
    )

   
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