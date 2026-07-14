import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Login", page_icon="🔐")

st.title("🔐 Login")

email = st.text_input("Email")
password = st.text_input("Password", type="password")

col1, col2 = st.columns(2)

with col1:
    login = st.button("Login")

with col2:
    register = st.button("Register")

if register:
    st.switch_page("pages/Register.py")

if login:

    if email == "" or password == "":
        st.error("Please fill all fields.")

    else:

        data = {
            "email": email,
            "password": password
        }

        try:

            response = requests.post(
                f"{API_URL}/login",
                json=data
            )

            if response.status_code == 200:

                user = response.json()

                st.session_state.logged_in = True
                st.session_state.user_id = user["id"]
                st.session_state.name = user["name"]
                st.session_state.email = user["email"]
                st.session_state.role = user["role"]

                st.success("Login Successful")

                st.switch_page("pages/Dashboard.py")

            else:

                st.error("Invalid Email or Password")

        except Exception as e:

            st.error(str(e))