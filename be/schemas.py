from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


# ======================================================
# USER SCHEMAS
# ======================================================

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: str
    name: str
    email: EmailStr
    role: str

    class Config:
        from_attributes = True


# ======================================================
# RECRUITER SCHEMAS
# ======================================================

class RecruiterCreate(BaseModel):
    user_id: str
    company_name: str
    company_email: Optional[str] = None
    company_phone: Optional[str] = None
    company_location: Optional[str] = None


class RecruiterResponse(BaseModel):
    id: str
    user_id: str
    company_name: str
    company_email: Optional[str]
    company_phone: Optional[str]
    company_location: Optional[str]

    class Config:
        from_attributes = True


# ======================================================
# JOB SEEKER SCHEMAS
# ======================================================

class JobSeekerCreate(BaseModel):
    user_id: str
    phone: Optional[str] = None
    skills: Optional[str] = None
    experience: Optional[str] = None
    education: Optional[str] = None
    resume: Optional[str] = None


class JobSeekerResponse(BaseModel):
    id: str
    user_id: str
    phone: Optional[str]
    skills: Optional[str]
    experience: Optional[str]
    education: Optional[str]
    resume: Optional[str]

    class Config:
        from_attributes = True


# ======================================================
# JOB SCHEMAS
# ======================================================

class JobCreate(BaseModel):
    recruiter_id: str
    title: str
    company_name: str
    description: str
    location: str
    salary: float
    experience: str
    skills: str
    job_type: str


class JobUpdate(BaseModel):
    title: Optional[str] = None
    company_name: Optional[str] = None
    description: Optional[str] = None
    location: Optional[str] = None
    salary: Optional[float] = None
    experience: Optional[str] = None
    skills: Optional[str] = None
    job_type: Optional[str] = None


class JobResponse(BaseModel):
    id: str
    recruiter_id: str
    title: str
    company_name: str
    description: str
    location: str
    salary: float
    experience: str
    skills: str
    job_type: str
    created_at: datetime

    class Config:
        from_attributes = True


# ======================================================
# APPLICATION SCHEMAS
# ======================================================

class ApplicationCreate(BaseModel):
    job_id: str
    jobseeker_id: str


class ApplicationUpdate(BaseModel):
    status: str


class ApplicationResponse(BaseModel):
    id: str
    job_id: str
    jobseeker_id: str
    status: str
    applied_at: datetime

    class Config:
        from_attributes = True


# ======================================================
# LOGIN RESPONSE
# ======================================================

class LoginResponse(BaseModel):
    id: str
    name: str
    email: EmailStr
    role: str

    class Config:
        from_attributes = True


# ======================================================
# DASHBOARD RESPONSE
# ======================================================

class DashboardResponse(BaseModel):
    total_jobs: int
    recruiter_jobs: int
    applied_jobs: int


# ======================================================
# COMMON MESSAGE RESPONSE
# ======================================================

class MessageResponse(BaseModel):
    message: str