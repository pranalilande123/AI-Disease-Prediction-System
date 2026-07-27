import streamlit as st
from database.database import register_user, login_user

st.set_page_config(page_title="Login", page_icon="🔐")

st.title("🔐 AI Disease Prediction System")

menu = st.sidebar.selectbox(
    "Select Option",
    ["Login", "Register"]
)

if menu == "Register":

    st.subheader("Create New Account")

    username = st.text_input("Username")

    if st.button("Register"):

        if register_user(username):
            st.success("Account Created Successfully!")
        else:
            st.error("Username already exists.")

else:

    st.subheader("Login")

    username = st.text_input("Username")

    if st.button("Login"):

        user = login_user(username)

        if user:
            st.success("Login Successful!")
        else:
            st.error("Invalid Username")
