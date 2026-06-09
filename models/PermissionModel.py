from sqlalchemy import Column, Integer, String, DateTime, ForeignKey,UniqueConstraint
from sqlalchemy.orm import relationship
from datetime import datetime
from auth.database import Base


class permission(Base):
    __tablename__ = "permissions"

    id = Column(Integer, primary_key=True)
    module = Column(String(150), nullable=False)
    action = Column(String(150), nullable=False)
    name = Column(String(150), nullable=False)
    company_id=Column(Integer,ForeignKey("user.id"),nullable=True)

    __table_args__ = (
    UniqueConstraint("company_id", "name", name="uq_company_permission"),
)
    # ✅ SAFE timestamps (Python-side)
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
