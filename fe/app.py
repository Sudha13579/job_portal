import streamlit as st

# -------------------- Page Configuration --------------------
st.set_page_config(
    page_title="AI Job Portal",
    page_icon="💼",
    layout="wide"
)

# -------------------- Session --------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "role" not in st.session_state:
    st.session_state.role = ""

if "name" not in st.session_state:
    st.session_state.name = ""

# -------------------- Home --------------------
def home():

    st.title("💼 AI Job Portal")

    st.markdown("---")

    st.write("""
Welcome to the AI Job Portal

Features

- Recruiter Dashboard
- Job Seeker Dashboard
- Job Management
- Applications
- Profile Management
- Admin Dashboard
""")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Login"):
            st.switch_page("pages/Login.py")

    with col2:
        if st.button("Register"):
            st.switch_page("pages/Register.py")


# -------------------- Sidebar --------------------
def sidebar():

    st.sidebar.title("Navigation")

    st.sidebar.success(f"Welcome {st.session_state.name}")

    page = st.sidebar.radio(
        "Select Page",
        [
            "Dashboard",
            "Jobs",
            "Applications",
            "Profile"
        ]
    )

    if st.session_state.role == "recruiter":

        st.sidebar.markdown("### Recruiter")

        recruiter_page = st.sidebar.radio(
            "Recruiter Menu",
            [
                "Recruiter Dashboard"
            ]
        )

        if recruiter_page == "Recruiter Dashboard":
            st.switch_page("pages/Recruiter.py")

    elif st.session_state.role == "jobseeker":

        st.sidebar.markdown("### Job Seeker")

        seeker_page = st.sidebar.radio(
            "Job Seeker Menu",
            [
                "Job Seeker Dashboard"
            ]
        )

        if seeker_page == "Job Seeker Dashboard":
            st.switch_page("pages/JobSeeker.py")

    # elif st.session_state.role == "admin":

    #     if st.sidebar.button("Admin Dashboard"):
    #         st.switch_page("pages/Admin.py")

    if page == "Dashboard":
        st.switch_page("pages/Dashboard.py")

    elif page == "Jobs":
        st.switch_page("pages/Jobs.py")

    elif page == "Applications":
        st.switch_page("pages/Applications.py")

    # elif page == "Profile":
    #     st.switch_page("pages/Profile.py")

    st.sidebar.markdown("---")

    if st.sidebar.button("Logout"):

        st.session_state.logged_in = False
        st.session_state.role = ""
        st.session_state.name = ""

        st.switch_page("app.py")


# -------------------- Main --------------------

if st.session_state.logged_in:

    sidebar()

else:

    home()