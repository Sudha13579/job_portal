import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Jobs",
    page_icon="💼",
    layout="wide"
)

if "logged_in" not in st.session_state:
    st.warning("Please Login")
    st.switch_page("pages/Login.py")

st.title("💼 Available Jobs")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    keyword = st.text_input("Search Job")

with col2:
    location = st.text_input("Location")

if st.button("Search"):

    try:

        response = requests.get(f"{API_URL}/jobs")

        jobs = response.json()

    except:

        jobs = []

else:

    try:

        response = requests.get(f"{API_URL}/jobs")

        jobs = response.json()

    except:

        jobs = []

st.markdown("---")

if len(jobs) == 0:

    st.info("No Jobs Found")

else:

    for job in jobs:

        with st.container():

            st.subheader(job["title"])

            c1, c2 = st.columns(2)

            with c1:

                st.write("Company :", job["company_name"])
                st.write("Location :", job["location"])
                st.write("Salary :", job["salary"])

            with c2:

                st.write("Experience :", job["experience"])
                st.write("Job Type :", job["job_type"])
                st.write("Skills :", job["skills"])

            st.write(job["description"])

            col1, col2 = st.columns(2)

            with col1:

                if st.button(
                    "Apply",
                    key=f'apply_{job["id"]}'
                ):

                    data = {

                        "job_id": job["id"],
                        "jobseeker_id": st.session_state.user_id

                    }

                    try:

                        r = requests.post(
                            f"{API_URL}/applications",
                            json=data
                        )

                        if r.status_code == 201:

                            st.success("Applied Successfully")

                        else:

                            st.error("Already Applied")

                    except:

                        st.error("Server Error")

            with col2:

                if st.button(
                    "Save Job",
                    key=f'save_{job["id"]}'
                ):

                    st.success("Job Saved")

            st.divider()