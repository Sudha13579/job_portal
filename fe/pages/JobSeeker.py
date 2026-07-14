import streamlit as st

st.set_page_config(page_title="Job Seeker", page_icon="👨‍💻", layout="wide")

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please Login")
    st.switch_page("pages/Login.py")

if st.session_state.role != "jobseeker":
    st.error("Access Denied")
    st.stop()

st.title("👨‍💻 Job Seeker Dashboard")

st.write(f"Welcome {st.session_state.name}")

menu = st.sidebar.radio(

    "Job Seeker Menu",

    [
        "Browse Jobs",
        "Search Jobs",
        "Saved Jobs",
        "My Applications"
    ]

)

# ---------------- Browse Jobs ----------------

if menu == "Browse Jobs":

    st.header("Available Jobs")

    st.dataframe(

        [
            {
                "Company": "Google",
                "Role": "Python Developer",
                "Location": "Hyderabad"
            },
            {
                "Company": "Microsoft",
                "Role": "ML Engineer",
                "Location": "Bangalore"
            }
        ]

    )

# ---------------- Search ----------------

elif menu == "Search Jobs":

    keyword = st.text_input("Search")

    if st.button("Search"):

        st.success(f"Searching for {keyword}")

# ---------------- Saved Jobs ----------------

elif menu == "Saved Jobs":

    st.header("Saved Jobs")

    st.dataframe(

        [
            {
                "Company": "Amazon",
                "Role": "AI Engineer"
            }
        ]

    )

# ---------------- Applications ----------------

elif menu == "My Applications":

    st.header("My Applications")

    st.dataframe(

        [
            {
                "Company": "Google",
                "Role": "Python Developer",
                "Status": "Applied"
            },
            {
                "Company": "Infosys",
                "Role": "AI Engineer",
                "Status": "Interview Scheduled"
            }
        ]

    )