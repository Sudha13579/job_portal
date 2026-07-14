import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Applications",
    page_icon="📄",
    layout="wide"
)

if "logged_in" not in st.session_state:
    st.warning("Please Login")
    st.switch_page("pages/Login.py")

st.title("📄 My Applications")

st.markdown("---")

try:

    response = requests.get(

        f"{API_URL}/applications/{st.session_state.user_id}"

    )

    applications = response.json()

except:

    applications = []

if len(applications) == 0:

    st.info("No Applications Found")

else:

    for app in applications:

        with st.container():

            st.subheader(app["title"])

            st.write("Company :", app["company"])

            st.write("Location :", app["location"])

            st.write("Status :", app["status"])

            st.write("Applied On :", app["applied_at"])

            col1, col2 = st.columns(2)

            with col1:

                if st.button(

                    "View Job",

                    key=f'view_{app["id"]}'

                ):

                    st.success("Open Job Details Page")

            with col2:

                if app["status"] == "Applied":

                    if st.button(

                        "Withdraw",

                        key=f'withdraw_{app["id"]}'

                    ):

                        try:

                            r = requests.delete(

                                f"{API_URL}/applications/{app['id']}"

                            )

                            if r.status_code == 200:

                                st.success("Application Withdrawn")

                                st.rerun()

                            else:

                                st.error("Unable to Withdraw")

                        except:

                            st.error("Server Error")

            st.divider()