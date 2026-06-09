from sqlalchemy import Column,String,Integer,ForeignKey
from auth.database import Base


class EmployeeProfileMap(Base):
    __tablename__="employee_profile_mapping"
    
    id=Column(Integer,primary_key=True)
    
    company_id=Column(Integer,ForeignKey("user.id"))
    
    user_id=Column(Integer,ForeignKey("user.id"))
    personal_info_id =Column(Integer,ForeignKey("employee_personal_info.id"))
    professional_info_id=Column(Integer,ForeignKey("employee_professional_experience.id"))
    official_info_id =Column(Integer,ForeignKey("employee_official_info.id"))
    education_info_id =Column(Integer,ForeignKey("employee_education_information.id"))
    document_info_id =Column(Integer,ForeignKey("employee_personal_documents.id"))
    designation_id =Column(Integer,ForeignKey("designations.id"))