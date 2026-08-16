import streamlit as st

st.set_page_config(
    page_title="Login Page",
    page_icon="🔐"
)

st.title("🔐 Welcome to My Login Page")

st.subheader("Please login to continue")

st.write("Enter your username and password below.")

username = st.text_input("Username")

password = st.text_input("Password", type="password")

if st.button("Login"):
    if username == "admin" and password == "1234":
        st.success("Login Successful! Welcome 🎉")
    else:
        st.error("Invalid username or password.")

# Button to refresh the page
if st.button("Click Me"):
    st.rerun()