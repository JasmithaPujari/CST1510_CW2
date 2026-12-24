import bcrypt
import streamlit as st
 
from guard import require_login
 
def login(username, password, users):
    hashed = users.get(username)
    if hashed is None:
        return False
    return bcrypt.checkpw(password.encode(), hashed)
 
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "users" not in st.session_state:  
    st.session_state.users = {}
 
if not st.session_state.logged_in:
    with st.form("register_form"):
        reg_user = st.text_input("New username")
        reg_pass = st.text_input("New password", type="password")
        registered = st.form_submit_button("Register")
    if registered:
        st.session_state.users[reg_user] = bcrypt.hashpw(reg_pass.encode(), bcrypt.gensalt())
        st.success(f"Registered {reg_user}.")
 
    with st.form("login_form"):
        user = st.text_input("Username")
        pwd = st.text_input("Password", type="password")
        logged = st.form_submit_button("Log in")
    if logged:
        if login(user, pwd, st.session_state.users):
            st.session_state.logged_in = True
            st.rerun()   # redraw straight away as logged in
        else:
            st.error("Wrong username or password.")
 
require_login()   # nothing below runs when logged out
 
st.title("Household Waste Dashboard")
with st.form("waste_form"):
    member = st.text_input("Household member")
    bin_type = st.text_input("Bin type")
    saved = st.form_submit_button("Save")
if saved:
    st.success(f"Saved {member}'s {bin_type} bin.")
 
if st.button("Log out"):
    st.session_state.logged_in = False
    st.rerun()