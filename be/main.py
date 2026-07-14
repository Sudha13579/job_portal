from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from database import get_db
import crud
import schemas

app = FastAPI(
    title="AI Job Portal API",
    version="1.0"
)

# -------------------------------
# CORS
# -------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------
# Home
# -------------------------------

@app.get("/")
def home():
    return {
        "message": "AI Job Portal Backend Running"
    }

# ===========================================================
# REGISTER
# ===========================================================

@app.post("/register", status_code=201)
def register(
    user: schemas.UserCreate,
    db: Session = Depends(get_db)
):

    existing = crud.get_user_by_email(db, user.email)

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    return crud.create_user(db, user)


# ===========================================================
# LOGIN
# ===========================================================

@app.post("/login")
def login(
    user: schemas.UserLogin,
    db: Session = Depends(get_db)
):

    db_user = crud.login_user(
        db,
        user.email,
        user.password
    )

    if db_user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid Email or Password"
        )

    return db_user


# ===========================================================
# GET ALL JOBS
# ===========================================================

@app.get("/jobs")
def get_jobs(
    db: Session = Depends(get_db)
):

    return crud.get_jobs(db)


# ===========================================================
# GET SINGLE JOB
# ===========================================================

@app.get("/jobs/{job_id}")
def get_job(
    job_id: str,
    db: Session = Depends(get_db)
):

    job = crud.get_job(db, job_id)

    if job is None:
        raise HTTPException(
            status_code=404,
            detail="Job Not Found"
        )

    return job


# ===========================================================
# CREATE JOB
# ===========================================================

@app.post("/jobs", status_code=201)
def create_job(
    job: schemas.JobCreate,
    db: Session = Depends(get_db)
):

    return crud.create_job(
        db,
        job
    )


# ===========================================================
# UPDATE JOB
# ===========================================================

@app.put("/jobs/{job_id}")
def update_job(
    job_id: str,
    job: schemas.JobCreate,
    db: Session = Depends(get_db)
):

    updated = crud.update_job(
        db,
        job_id,
        job
    )

    if updated is None:
        raise HTTPException(
            status_code=404,
            detail="Job Not Found"
        )

    return updated


# ===========================================================
# DELETE JOB
# ===========================================================

@app.delete("/jobs/{job_id}")
def delete_job(
    job_id: str,
    db: Session = Depends(get_db)
):

    deleted = crud.delete_job(
        db,
        job_id
    )

    if deleted is None:
        raise HTTPException(
            status_code=404,
            detail="Job Not Found"
        )

    return {
        "message": "Job Deleted Successfully"
    }


# ===========================================================
# APPLY JOB
# ===========================================================

@app.post("/applications", status_code=201)
def apply_job(
    application: schemas.ApplicationCreate,
    db: Session = Depends(get_db)
):

    already = crud.check_application(
        db,
        application.job_id,
        application.jobseeker_id
    )

    if already:

        raise HTTPException(
            status_code=400,
            detail="Already Applied"
        )

    return crud.apply_job(
        db,
        application
    )


# ===========================================================
# MY APPLICATIONS
# ===========================================================

@app.get("/applications/{jobseeker_id}")
def my_applications(
    jobseeker_id: str,
    db: Session = Depends(get_db)
):

    return crud.get_applications(
        db,
        jobseeker_id
    )


# ===========================================================
# WITHDRAW APPLICATION
# ===========================================================

@app.delete("/applications/{application_id}")
def withdraw_application(
    application_id: str,
    db: Session = Depends(get_db)
):

    deleted = crud.delete_application(
        db,
        application_id
    )

    if deleted is None:
        raise HTTPException(
            status_code=404,
            detail="Application Not Found"
        )

    return {
        "message": "Application Withdrawn"
    }


# ===========================================================
# RECRUITER JOBS
# ===========================================================

@app.get("/recruiter/jobs/{recruiter_id}")
def recruiter_jobs(
    recruiter_id: str,
    db: Session = Depends(get_db)
):

    return crud.get_recruiter_jobs(
        db,
        recruiter_id
    )


# ===========================================================
# RECRUITER APPLICANTS
# ===========================================================

@app.get("/recruiter/applicants/{job_id}")
def applicants(
    job_id: str,
    db: Session = Depends(get_db)
):

    return crud.get_applicants(
        db,
        job_id
    )


# ===========================================================
# DASHBOARD
# ===========================================================

@app.get("/dashboard/{user_id}")
def dashboard(
    user_id: str,
    db: Session = Depends(get_db)
):

    return crud.dashboard(
        db,
        user_id
    )