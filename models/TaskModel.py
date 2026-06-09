from sqlalchemy import Column, Integer, String, Date, ForeignKey,DateTime
from auth.database import Base
from sqlalchemy.orm import relationship
from datetime import datetime,timezone

class TaskModel(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    
    user_id = Column(Integer, ForeignKey("user.id"))     # task kis user ka hai
    
    description = Column(String(255), nullable=False)

    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)

    status = Column(String(20), default="Pending")  
    
    created_at = Column(
        DateTime(timezone=True),
        default=datetime.utcnow,
        nullable=False
    )

    updated_at = Column(
        DateTime(timezone=True),
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=True
    )

    # ✅ FK to user table
    created_by = Column(Integer, ForeignKey("user.id"), nullable=True)
    updated_by = Column(Integer, ForeignKey("user.id"), nullable=True)

    # ✅ Relationships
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

    # Allowed values → Pending, Under Process, Completed
