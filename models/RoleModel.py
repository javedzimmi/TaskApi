from sqlalchemy import Column,Integer,String,DateTime,ForeignKey,UniqueConstraint
from auth.database import Base
from datetime import datetime,timezone
from sqlalchemy.orm import relationship

class Role(Base):
    __tablename__="roles"
    id=Column(Integer , primary_key=True)
    
    name=Column(String(100),nullable=False)   
    
    company_id=Column(Integer,ForeignKey("user.id"))
    
    __table_args__=(
        UniqueConstraint(
            "name",
            "company_id",
            name="uq_role_name_company"
        ),
        
    )
    created_at = Column(
    DateTime(timezone=True),
    default=lambda: datetime.now(timezone.utc),
    nullable=False
    )

    updated_at = Column(
    DateTime(timezone=True),
    default=lambda: datetime.now(timezone.utc),
    onupdate=lambda: datetime.now(timezone.utc)
    )
    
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