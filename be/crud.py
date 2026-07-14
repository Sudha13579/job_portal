from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

import uuid

import models
import schemas

from auth import hash_password, verify_password


# ==========================================================
# GET USER BY EMAIL
# ==========================================================

def get_user_by_email(db: Session, email: str):
    """
    Returns user by email.

    Args:
        db : Database Session
        email : User Email

    Returns:
        User Object / None
    """

    return (
        db.query(models.User)
        .filter(models.User.email == email)
        .first()
    )


# ==========================================================
# CREATE USER
# ==========================================================

def create_user(db: Session, user: schemas.UserCreate):

    try:

        new_user = models.User(
            id=str(uuid.uuid4()),
            name=user.name,
            email=user.email,
            password=hash_password(user.password),
            role=user.role
        )

        db.add(new_user)

        db.commit()

        db.refresh(new_user)

        return new_user

    except SQLAlchemyError:

        db.rollback()

        raise


# ==========================================================
# LOGIN USER
# ==========================================================

def login_user(
        db: Session,
        email: str,
        password: str
):

    user = get_user_by_email(db, email)

    if user is None:
        return None

    if not verify_password(
            password,
            user.password
    ):
        return None

    return {

        "id": user.id,

        "name": user.name,

        "email": user.email,

        "role": user.role

    }


# ==========================================================
# CREATE RECRUITER
# ==========================================================

def create_recruiter(
        db: Session,
        recruiter: schemas.RecruiterCreate
):

    try:

        new_recruiter = models.Recruiter(

            id=str(uuid.uuid4()),

            user_id=recruiter.user_id,

            company_name=recruiter.company_name,

            company_email=recruiter.company_email,

            company_phone=recruiter.company_phone,

            company_location=recruiter.company_location

        )

        db.add(new_recruiter)

        db.commit()

        db.refresh(new_recruiter)

        return new_recruiter

    except SQLAlchemyError:

        db.rollback()

        raise


# ==========================================================
# CREATE JOB SEEKER
# ==========================================================

def create_job_seeker(
        db: Session,
        seeker: schemas.JobSeekerCreate
):

    try:

        new_seeker = models.JobSeeker(

            id=str(uuid.uuid4()),

            user_id=seeker.user_id,

            phone=seeker.phone,

            skills=seeker.skills,

            experience=seeker.experience,

            education=seeker.education,

            resume=seeker.resume

        )

        db.add(new_seeker)

        db.commit()

        db.refresh(new_seeker)

        return new_seeker

    except SQLAlchemyError:

        db.rollback()

        raise


# ==========================================================
# CREATE JOB
# ==========================================================

def create_job(
        db: Session,
        job: schemas.JobCreate
):

    try:

        new_job = models.Job(

            id=str(uuid.uuid4()),

            recruiter_id=job.recruiter_id,

            title=job.title,

            company_name=job.company_name,

            description=job.description,

            location=job.location,

            salary=job.salary,

            experience=job.experience,

            skills=job.skills,

            job_type=job.job_type

        )

        db.add(new_job)

        db.commit()

        db.refresh(new_job)

        return new_job

    except SQLAlchemyError:

        db.rollback()

        raise
def get_job(db: Session, job_id: str):
    """
    Returns a single job by ID.
    """

    job = (
        db.query(models.Job)
        .filter(models.Job.id == job_id)
        .first()
    )

    return job


# ==========================================================
# UPDATE JOB
# ==========================================================

def update_job(
    db: Session,
    job_id: str,
    job: schemas.JobUpdate
):
    """
    Updates an existing job.
    """

    db_job = (
        db.query(models.Job)
        .filter(models.Job.id == job_id)
        .first()
    )

    if db_job is None:
        return None

    try:

        update_data = job.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(db_job, key, value)

        db.commit()

        db.refresh(db_job)

        return db_job

    except SQLAlchemyError:

        db.rollback()

        raise


# ==========================================================
# DELETE JOB
# ==========================================================

def delete_job(
    db: Session,
    job_id: str
):
    """
    Deletes a job.
    """

    db_job = (
        db.query(models.Job)
        .filter(models.Job.id == job_id)
        .first()
    )

    if db_job is None:
        return None

    try:

        db.delete(db_job)

        db.commit()

        return db_job

    except SQLAlchemyError:

        db.rollback()

        raise


# ==========================================================
# CHECK APPLICATION
# ==========================================================

def check_application(
    db: Session,
    job_id: str,
    jobseeker_id: str
):
    """
    Checks whether the job seeker has already applied
    for the specified job.
    """

    application = (
        db.query(models.Application)
        .filter(
            models.Application.job_id == job_id,
            models.Application.jobseeker_id == jobseeker_id
        )
        .first()
    )

    return application
# ==========================================================
# APPLY JOB
# ==========================================================

def apply_job(
    db: Session,
    application: schemas.ApplicationCreate
):

    try:

        new_application = models.Application(

            id=str(uuid.uuid4()),

            job_id=application.job_id,

            jobseeker_id=application.jobseeker_id,

            status="Applied"

        )

        db.add(new_application)

        db.commit()

        db.refresh(new_application)

        return new_application

    except SQLAlchemyError:

        db.rollback()

        raise
# ==========================================================
# GET APPLICATIONS
# ==========================================================

def get_applications(
    db: Session,
    jobseeker_id: str
):

    applications = (

        db.query(

            models.Application,

            models.Job.title,

            models.Job.company_name,

            models.Job.location

        )

        .join(
            models.Job,
            models.Application.job_id == models.Job.id
        )

        .filter(
            models.Application.jobseeker_id == jobseeker_id
        )

        .all()

    )

    result = []

    for app, title, company, location in applications:

        result.append({

            "id": app.id,

            "job_id": app.job_id,

            "title": title,

            "company": company,

            "location": location,

            "status": app.status,

            "applied_at": app.applied_at

        })

    return result
# ==========================================================
# DELETE APPLICATION
# ==========================================================

def delete_application(
    db: Session,
    application_id: str
):

    application = (

        db.query(models.Application)

        .filter(
            models.Application.id == application_id
        )

        .first()

    )

    if application is None:

        return None

    try:

        db.delete(application)

        db.commit()

        return application

    except SQLAlchemyError:

        db.rollback()

        raise
# ==========================================================
# RECRUITER JOBS
# ==========================================================

def get_recruiter_jobs(
    db: Session,
    recruiter_id: str
):

    jobs = (

        db.query(models.Job)

        .filter(
            models.Job.recruiter_id == recruiter_id
        )

        .order_by(
            models.Job.created_at.desc()
        )

        .all()

    )

    return jobs
# ==========================================================
# GET APPLICANTS
# ==========================================================

def get_applicants(
    db: Session,
    job_id: str
):

    applicants = (

        db.query(

            models.Application,

            models.JobSeeker,

            models.User

        )

        .join(

            models.JobSeeker,

            models.Application.jobseeker_id == models.JobSeeker.id

        )

        .join(

            models.User,

            models.JobSeeker.user_id == models.User.id

        )

        .filter(

            models.Application.job_id == job_id

        )

        .all()

    )

    result = []

    for application, seeker, user in applicants:

        result.append({

            "application_id": application.id,

            "jobseeker_id": seeker.id,

            "name": user.name,

            "email": user.email,

            "phone": seeker.phone,

            "skills": seeker.skills,

            "experience": seeker.experience,

            "education": seeker.education,

            "status": application.status,

            "applied_at": application.applied_at

        })

    return result
# ==========================================================
# DASHBOARD
# ==========================================================

def dashboard(
    db: Session,
    user_id: str
):

    total_jobs = db.query(models.Job).count()

    recruiter = (

        db.query(models.Recruiter)

        .filter(
            models.Recruiter.user_id == user_id
        )

        .first()

    )

    seeker = (

        db.query(models.JobSeeker)

        .filter(
            models.JobSeeker.user_id == user_id
        )

        .first()

    )

    recruiter_jobs = 0
    applied_jobs = 0

    if recruiter:

        recruiter_jobs = (

            db.query(models.Job)

            .filter(
                models.Job.recruiter_id == recruiter.id
            )

            .count()

        )

    if seeker:

        applied_jobs = (

            db.query(models.Application)

            .filter(
                models.Application.jobseeker_id == seeker.id
            )

            .count()

        )

    return {

        "total_jobs": total_jobs,

        "recruiter_jobs": recruiter_jobs,

        "applied_jobs": applied_jobs

    }


