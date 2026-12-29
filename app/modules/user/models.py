import enum
from sqlalchemy import Column, DateTime, Enum, Integer, String, Date, Boolean, false, Text
from app.core.database import Base

class GenderEnum(enum.Enum):
    Male = "Male"
    Female = "Female"
    Other = "Other"

class UserType(Base):
    __tablename__ = "users_type"
    __table_args__ = {"mysql_engine": "InnoDB"}

    id = Column(Integer, primary_key=True, index=True)
    type_name = Column(String(10), nullable=False, unique=True, index=True)
    created_by = Column(Integer, nullable=True)
    updated_by = Column(Integer, nullable=True)
    created_at = Column(DateTime, nullable=True)
    updated_at = Column(DateTime, nullable=True)

class UserGender(Base):
    __tablename__ = "users_gender"
    __table_args__ = {"mysql_engine": "InnoDB"}

    id = Column(Integer, primary_key=True, index=True)
    gender_name = Column(String(10), nullable=False, unique=True, index=True)
    created_by = Column(Integer, nullable=True)
    updated_by = Column(Integer, nullable=True)
    created_at = Column(DateTime, nullable=True)
    updated_at = Column(DateTime, nullable=True)

class User(Base):
    __tablename__ = "users"
    __table_args__ = {"mysql_engine": "InnoDB"}

    id = Column(Integer, primary_key=True, index=True)
    user_identity = Column(String(255), unique=True, index=True, nullable=False)
    user_email = Column(String(255), nullable=False)
    user_mobile = Column(String(30), nullable=False)
    user_type = Column(String(10), server_default="USER", nullable=False)
    user_password = Column(String(255), nullable=False)
    user_status = Column(Boolean, nullable=False, default=0, server_default=false())
    created_by = Column(Integer, nullable=True)
    updated_by = Column(Integer, nullable=True)
    created_at = Column(DateTime, nullable=True)
    updated_at = Column(DateTime, nullable=True)

class UserProfile(Base):
    __tablename__ = "users_profile"
    __table_args__ = {"mysql_engine": "InnoDB"}
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False, index=True)
    profile_first_name = Column(String(100), nullable=True)
    profile_middle_name = Column(String(100), nullable=True)
    profile_last_name = Column(String(100), nullable=True)
    profile_gender = Column(Enum(GenderEnum), nullable=False)
    profile_date_of_birth = Column(Date, nullable=False)
    profile_birth_certificate = Column(String(50), nullable=True)
    profile_national_identity = Column(String(50), nullable=True)
    profile_passport = Column(String(50), nullable=True)
    profile_photo_id = Column(Integer, nullable=True)
    profile_signature_id = Column(Integer, nullable=True)
    profile_nationality_id = Column(Integer, nullable=True)
    profile_father_name = Column(String(255), nullable=True)
    profile_mother_name = Column(String(255), nullable=True)
    profile_marital_status = Column(String(30), nullable=True)
    profile_spouse_name = Column(String(255), nullable=True)
    created_by = Column(Integer, nullable=True)
    updated_by = Column(Integer, nullable=True)
    created_at = Column(DateTime, nullable=True)
    updated_at = Column(DateTime, nullable=True)

class UserEduction(Base):
    __tablename__ = "users_education"
    __table_args__ = {"mysql_engine": "InnoDB"}
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False, index=True)
    education_institution_name = Column(String(255), nullable=False)
    education_degree = Column(String(150), nullable=True)
    education_field_of_study = Column(String(150), nullable=True)
    education_result_type = Column(String(30), nullable=True)
    education_result = Column(String(30), nullable=True)
    education_start_date= Column(Date, nullable=True)
    education_end_date = Column(Date, nullable=True)
    education_description = Column(Text, nullable=True)
    education_is_current = Column(Boolean, nullable=True, default=0, server_default=false())
    education_display_order = Column(Integer, nullable=True)
    created_by = Column(Integer, nullable=True)
    updated_by = Column(Integer, nullable=True)
    created_at = Column(DateTime, nullable=True)
    updated_at = Column(DateTime, nullable=True)

class UserEduction(Base):
    __tablename__ = "users_certification"
    __table_args__ = {"mysql_engine": "InnoDB"}
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False, index=True)
    certification_name = Column(String(255), nullable=False)
    certification_issuing_organization = Column(String(255), nullable=False)
    certification_issue_date= Column(Date, nullable=True)
    certification_expiry_date= Column(Date, nullable=True)
    certification_credential_id = Column(String(150), nullable=True)
    certification_credential_url = Column(String(500), nullable=True)
    certification_credential_file = Column(String(500), nullable=True)
    created_by = Column(Integer, nullable=True)
    updated_by = Column(Integer, nullable=True)
    created_at = Column(DateTime, nullable=True)
    updated_at = Column(DateTime, nullable=True)        

