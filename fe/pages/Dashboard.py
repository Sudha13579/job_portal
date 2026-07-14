import streamlit as st

st.set_page_config(page_title="Dashboard", page_icon="🏠", layout="wide")

# Check Login
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please Login First")
    st.switch_page("pages/Login.py")

st.title("🏠 Dashboard")

st.write(f"Welcome **{st.session_state.name}**")

st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Available Jobs", "120")

with col2:
    st.metric("Applied Jobs", "5")

with col3:
    st.metric("Saved Jobs", "8")

st.markdown("---")

st.subheader("Quick Actions")

c1, c2, c3 = st.columns(3)

with c1:
    if st.button("Browse Jobs"):
        st.switch_page("pages/Jobs.py")

with c2:
    if st.button("Applications"):
        st.switch_page("pages/Applications.py")

with c3:
    if st.button("Profile"):
        st.switch_page("pages/Profile.py")

st.markdown("---")

if st.session_state.role == "recruiter":

    st.info("Recruiter Account")

    if st.button("Go to Recruiter Dashboard"):
        st.switch_page("pages/Recruiter.py")

elif st.session_state.role == "jobseeker":

    st.info("Job Seeker Account")

    if st.button("Go to Job Seeker Dashboard"):
        st.switch_page("pages/JobSeeker.py")