import streamlit as st

st.set_page_config(page_title="Recruiter Dashboard", page_icon="🏢", layout="wide")

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please Login")
    st.switch_page("pages/Login.py")

if st.session_state.role != "recruiter":
    st.error("Access Denied")
    st.stop()

st.title("🏢 Recruiter Dashboard")

st.write(f"Welcome {st.session_state.name}")

menu = st.sidebar.radio(

    "Recruiter Menu",

    [
        "Create Job",
        "My Jobs",
        "Applicants"
    ]

)

# ---------------- Create Job ----------------

if menu == "Create Job":

    st.header("Create Job")

    title = st.text_input("Job Title")

    location = st.text_input("Location")

    salary = st.number_input("Salary", 0)

    experience = st.text_input("Experience")

    skills = st.text_area("Skills")

    job_type = st.selectbox(

        "Job Type",

        [
            "Full Time",
            "Part Time",
            "Internship",
            "Remote"
        ]

    )

    description = st.text_area("Description")

    if st.button("Create Job"):

        st.success("Call FastAPI POST /jobs here")

# ---------------- My Jobs ----------------

elif menu == "My Jobs":

    st.header("My Jobs")

    st.info("Display Recruiter's Jobs")

    st.dataframe(

        [
            {
                "Title": "Python Developer",
                "Location": "Hyderabad",
                "Salary": 600000
            },
            {
                "Title": "ML Engineer",
                "Location": "Bangalore",
                "Salary": 900000
            }
        ]

    )

# ---------------- Applicants ----------------

elif menu == "Applicants":

    st.header("Applicants")

    st.dataframe(

        [
            {
                "Name": "Sudha",
                "Job": "Python Developer",
                "Status": "Applied"
            },
            {
                "Name": "Rahul",
                "Job": "ML Engineer",
                "Status": "Shortlisted"
            }
        ]

    )