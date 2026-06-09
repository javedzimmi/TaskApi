import re
from utils.activity_logger import log_user_activity

from fastapi import HTTPException,status
from fastapi.responses import JSONResponse
from models.UserModel import UserModel,utc_now
from utils.hash_utils import get_password_hash, verify_password




import random
 
from utils.lang_helper import toast
 
from ToastKeys.ToastMessageKeys import ToastMessageKeys
from utils.message_helper import get_toast_message

from models.DesignationModel import Designation
from models.EmpModel.EmpProfileMaping import EmployeeProfileMap
from models.EmpModel.ProfessionalExperience import ProfessionalExperience
from models.EmpModel.EducationalInfo import EducationInformation
from models.EmpModel.OfficialIfo import EmployeeOfficialInfo
from models.EmpModel.PersonalInfo import EmployeePersonalInfo
from models.EmpModel.EmpDocument import EmployeePersonalDocument


# --------------emp create -------------------------------------------------
async def create_emp(emp_data, db, current_user):
    try:
        if not (current_user.is_company or current_user.is_super_admin):
            raise HTTPException(403, "Access denied")

        # company_id decide
        if current_user.is_super_admin:
            if not emp_data.company_id:
                raise HTTPException(400, "company_id required")
            company_id = emp_data.company_id
        else:
            company_id = current_user.id

        # duplicate email check (company wise)
        existing_user = db.query(UserModel).filter(
            UserModel.email == emp_data.email,
            UserModel.company_id == company_id
        ).first()

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=toast("EMAIL_EXIST", None)
            )

        # password match
        if emp_data.password != emp_data.confirm_password:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=toast("PASSWORD_NOT_MATCH", None)
            )

        # strong password check
        password_pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*#?&])[A-Za-z\d@$!#%*?&]{8,}$'
        if not re.match(password_pattern, emp_data.password):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=toast("WEAK_PASSWORD", None)
            )

        hashed_password = get_password_hash(emp_data.password)

        new_user = UserModel(
            name=emp_data.name,
            email=emp_data.email,
            password=hashed_password,
            is_company=False,
            is_super_admin=False,
            otp_verified=True,
            company_id=company_id,
            created_by=current_user.id
        )

        db.add(new_user)
        db.flush()  
        
        personal_info=EmployeePersonalInfo(
            gender=emp_data.gender,
            dob=emp_data.dob,
            mobile_number=emp_data.mobile_number,
            personal_email=emp_data.personal_email,
            emergency_contact=emp_data.emergency_contact,
            blood_group=emp_data.blood_group,
            marital_status=emp_data.marital_status,
            current_address=emp_data.current_address,
            
            city=emp_data.city,
            state=emp_data.state,
            pin_code=emp_data.pin_code,
            
        )
        
        db.add(personal_info)
        
        db.flush()  
        
        professional_experience=ProfessionalExperience(
            total_experience_year=emp_data.total_experience_year,
            skill_level=emp_data.skill_level,
            primary_skill=emp_data.primary_skill,
            current_responsibility=emp_data.current_responsibility,
            probation_period_months=emp_data.probation_period_months,
            confirmation_date=emp_data.confirmationa_date
            
        )
        db.add(professional_experience)
        db.flush()  
        official_info=EmployeeOfficialInfo(
            joining_date=emp_data.joining_date,
            employment_type=emp_data.employment_type,
            work_location=emp_data.work_location,
            shift=emp_data.shift
        )
        
        db.add(official_info)
        db.flush()  
        education_info=EducationInformation(
            highest_qualification=emp_data.highest_qualification,
            course_type=emp_data.course_type,
            education_status=emp_data.education_status
        )
        db.add(education_info)
        db.flush()  
        document_info=EmployeePersonalDocument(
            document_type=emp_data.document_type,
            document_file=emp_data.document_file,
            document_number=emp_data.document_number
        )
        
        db.add(document_info)
        db.flush()  
        # print("DESIGNATIONS FROM PAYLOAD 👉", emp_data.designations)
        # designation mapping
        d_id = emp_data.designation_id

        designation = db.query(Designation).filter(
                    Designation.id == d_id,
                    Designation.company_id == company_id
                        ).first()
        

        if not designation:
                raise HTTPException(400, "Invalid designation")

        db.add(EmployeeProfileMap(
                user_id=new_user.id,
                designation_id=d_id,
                personal_info_id=personal_info.id,
                professional_info_id=professional_experience.id,
                official_info_id=official_info.id,
                education_info_id=education_info.id,
                document_info_id=document_info.id,
                company_id=company_id
            ))

        db.commit()

        return {
            "success": True,
            "message": "Employee created successfully",
            "user_id": new_user.id
        }

    except HTTPException:
        db.rollback()
        raise
    except Exception as e:
        db.rollback()
        print("REAL ERROR 👉", e)
        raise

async def emp_details(user_id, db, current_user):
    try:
        if not (current_user.is_company or current_user.is_super_admin):
            raise HTTPException(403, "Access denied")

        user = db.query(UserModel).filter(UserModel.id == user_id).first()
        if not user:
            raise HTTPException(404, "user not found")

        mapping = db.query(EmployeeProfileMap).filter(
            EmployeeProfileMap.id == user_id
        ).first()

        if not mapping:
            raise HTTPException(404, "Employee mapping not found")

        personal_info = db.query(EmployeePersonalInfo).filter(
            EmployeePersonalInfo.id == mapping.personal_info_id
        ).first()

        professional_info = db.query(ProfessionalExperience).filter(
            ProfessionalExperience.id == mapping.professional_info_id
        ).first()

        official_info = db.query(EmployeeOfficialInfo).filter(
            EmployeeOfficialInfo.id == mapping.official_info_id
        ).first()

        education_info = db.query(EducationInformation).filter(
            EducationInformation.id == mapping.education_info_id
        ).first()

        document_info = db.query(EmployeePersonalDocument).filter(
            EmployeePersonalDocument.id == mapping.document_info_id
        ).first()

        designation = db.query(Designation).filter(
            Designation.id == mapping.designation_id
        ).first()

        return {
            "success": True,
            "data": {
                "user": {
                    "name": user.name,
                    "email": user.email,
                    "employee_id": user.employee_id,
                    "lang": user.lang,
                },

                "personal_info": {
                    "gender": personal_info.gender,
                    "dob": personal_info.dob,
                    "mobile_number": personal_info.mobile_number,
                    "personal_email": personal_info.personal_email,
                    "emergency_contact": personal_info.emergency_contact,
                    "blood_group": personal_info.blood_group,
                    "marital_status": personal_info.marital_status,
                    "current_address": personal_info.current_address,
                    "city": personal_info.city,
                    "state": personal_info.state,
                    "pin_code": personal_info.pin_code,
                },

                "professional_info": {
                    "total_experience_year": professional_info.total_experience_year,
                    "skill_level": professional_info.skill_level,
                    "primary_skill": professional_info.primary_skill,
                    "current_responsibility": professional_info.current_responsibility,
                    "probation_period_months": professional_info.probation_period_months,
                    "confirmation_date": professional_info.confirmation_date
                },

                "official_info": {
                    "joining_date": official_info.joining_date,
                    "employment_type": official_info.employment_type,
                    "work_location": official_info.work_location,
                    "shift": official_info.shift
                },

                "education_info": {
                    "highest_qualification": education_info.highest_qualification,
                    "course_type": education_info.course_type,
                    "education_status": education_info.education_status
                },

                "document_info": {
                    "document_type": document_info.document_type,
                    "document_file": document_info.document_file,
                    "document_number": document_info.document_number
                },

                "designation": {
                    "designation": designation.name
                }
            }
        }

    except HTTPException:
        raise

    except Exception as e:
  
        print("exxception",e)
        raise HTTPException(
            status_code=500,
            detail="Internal Server Error"
        )