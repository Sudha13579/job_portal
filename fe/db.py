import requests

# ======================================================
# FastAPI Backend URL
# ======================================================

API_URL = "http://127.0.0.1:8000"


# ======================================================
# AUTH
# ======================================================

def register_user(data):
    return requests.post(
        f"{API_URL}/register",
        json=data
    )


def login_user(data):
    return requests.post(
        f"{API_URL}/login",
        json=data
    )


# ======================================================
# JOBS
# ======================================================

def get_jobs():
    return requests.get(
        f"{API_URL}/jobs"
    )


def get_job(job_id):
    return requests.get(
        f"{API_URL}/jobs/{job_id}"
    )


def create_job(data):
    return requests.post(
        f"{API_URL}/jobs",
        json=data
    )


def update_job(job_id, data):
    return requests.put(
        f"{API_URL}/jobs/{job_id}",
        json=data
    )


def delete_job(job_id):
    return requests.delete(
        f"{API_URL}/jobs/{job_id}"
    )


# ======================================================
# APPLICATIONS
# ======================================================

def apply_job(data):
    return requests.post(
        f"{API_URL}/applications",
        json=data
    )


def get_applications(jobseeker_id):
    return requests.get(
        f"{API_URL}/applications/{jobseeker_id}"
    )


def delete_application(application_id):
    return requests.delete(
        f"{API_URL}/applications/{application_id}"
    )


# ======================================================
# RECRUITER
# ======================================================

def recruiter_jobs(recruiter_id):
    return requests.get(
        f"{API_URL}/recruiter/jobs/{recruiter_id}"
    )


def get_applicants(job_id):
    return requests.get(
        f"{API_URL}/recruiter/applicants/{job_id}"
    )


# ======================================================
# DASHBOARD
# ======================================================

def dashboard(user_id):
    return requests.get(
        f"{API_URL}/dashboard/{user_id}"
    )