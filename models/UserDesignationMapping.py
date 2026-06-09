from sqlalchemy import Integer,String,ForeignKey,DateTime,func,Column

from auth.database import Base

class UserDesignation(Base):
    __tablename__="user_designations"
    id=Column(Integer,primary_key=True)
    user_id=Column(Integer,ForeignKey("user.id"))
    designation_id = Column(Integer, ForeignKey("designations.id"))

    