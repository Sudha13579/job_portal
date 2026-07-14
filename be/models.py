from sqlalchemy import Column, String, Integer, Float, Text
from sqlalchemy import ForeignKey, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from database import Base


# =====================================================
# USERS TABLE
# =====================================================

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    role = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True),
                        server_default=func.now())

    recruiter = relationship(
        "Recruiter",
        back_populates="user",
        uselist=False
    )

    job_seeker = relationship(
        "JobSeeker",
        back_populates="user",
        uselist=False
    )


# =====================================================
# RECRUITER TABLE
# =====================================================

class Recruiter(Base):
    __tablename__ = "recruiter"

    id = Column(String, primary_key=True)

    user_id = Column(
        String,
        ForeignKey("users.id"),
        nullable=False
    )

    company_name = Column(String, nullable=False)
    company_email = Column(String)
    company_phone = Column(String)
    company_location = Column(String)

    created_at = Column(DateTime(timezone=True),
                        server_default=func.now())

    user = relationship(
        "User",
        back_populates="recruiter"
    )

    jobs = relationship(
        "Job",
        back_populates="recruiter"
    )


# =====================================================
# JOB SEEKER TABLE
# =====================================================

class JobSeeker(Base):
    __tablename__ = "job_seeker"

    id = Column(String, primary_key=True)

    user_id = Column(
        String,
        ForeignKey("users.id"),
        nullable=False
    )

    phone = Column(String)
    skills = Column(Text)
    experience = Column(String)
    education = Column(String)
    resume = Column(String)

    created_at = Column(DateTime(timezone=True),
                        server_default=func.now())

    user = relationship(
        "User",
        back_populates="job_seeker"
    )

    applications = relationship(
        "Application",
        back_populates="job_seeker"
    )


# =====================================================
# JOBS TABLE
# =====================================================

class Job(Base):
    __tablename__ = "jobs"

    id = Column(String, primary_key=True)

    recruiter_id = Column(
        String,
        ForeignKey("recruiter.id"),
        nullable=False
    )

    title = Column(String, nullable=False)

    company_name = Column(String)

    description = Column(Text)

    location = Column(String)

    salary = Column(Float)

    experience = Column(String)

    skills = Column(Text)

    job_type = Column(String)

    created_at = Column(DateTime(timezone=True),
                        server_default=func.now())

    recruiter = relationship(
        "Recruiter",
        back_populates="jobs"
    )

    applications = relationship(
        "Application",
        back_populates="job"
    )


# =====================================================
# APPLICATION TABLE
# =====================================================

class Application(Base):
    __tablename__ = "applications"

    id = Column(String, primary_key=True)

    job_id = Column(
        String,
        ForeignKey("jobs.id"),
        nullable=False
    )

    jobseeker_id = Column(
        String,
        ForeignKey("job_seeker.id"),
        nullable=False
    )

    status = Column(
        String,
        default="Applied"
    )

    applied_at = Column(DateTime(timezone=True),
                        server_default=func.now())

    job = relationship(
        "Job",
        back_populates="applications"
    )

    job_seeker = relationship(
        "JobSeeker",
        back_populates="applications"
    )