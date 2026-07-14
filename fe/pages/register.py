import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Register", page_icon="📝")

st.title("📝 User Registration")

name = st.text_input("Full Name")

email = st.text_input("Email")

password = st.text_input(
    "Password",
    type="password"
)

confirm_password = st.text_input(
    "Confirm Password",
    type="password"
)

role = st.selectbox(

    "Role",

    [
        "recruiter",
        "jobseeker"
    ]

)

col1, col2 = st.columns(2)

with col1:

    register = st.button("Register")

with col2:

    login = st.button("Back to Login")

if login:

    st.switch_page("pages/Login.py")

if register:

    if (
        name == ""
        or email == ""
        or password == ""
        or confirm_password == ""
    ):

        st.warning("Please fill all fields.")

    elif password != confirm_password:

        st.error("Passwords do not match.")

    else:

        data = {

            "name": name,
            "email": email,
            "password": password,
            "role": role

        }

        try:

            response = requests.post(

                f"{API_URL}/register",

                json=data

            )

            if response.status_code == 201:

                st.success("Registration Successful")

                st.switch_page("pages/Login.py")

            else:

                st.error(response.json()["detail"])

        except Exception as e:

            st.error(str(e))