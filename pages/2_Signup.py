import streamlit as st
from modules.db import init_db, email_exists, create_user
from modules.style import load_css

# --- Page config (set this early!) ---
st.set_page_config(page_title="Sign Up • AI Interview Assistant", page_icon="✨", layout="centered")

# Load CSS
load_css()

# Initialize DB
try:
    init_db()
except Exception as e:
    st.warning(f"DB init warning: {e}")

# --- Glass card wrapper ---
st.markdown('<div class="glass-card">', unsafe_allow_html=True)

# Page header
st.title("✨ Create Account")
st.caption("Join and start generating personalized interview questions.")

# Signup form
with st.form("signup_form"):
    name = st.text_input("Full Name")
    email = st.text_input("Email", placeholder="you@example.com")
    password = st.text_input("Password", type="password")
    confirm = st.text_input("Confirm Password", type="password")
    agree = st.checkbox("I agree to the Terms & Privacy Policy")
    submitted = st.form_submit_button("Create Account")

# --- Form submission handling ---
if submitted:
    if not (name and email and password and confirm):
        st.warning("⚠️ All fields are required.")
    elif password != confirm:
        st.error("❌ Passwords do not match.")
    elif not agree:
        st.error("⚠️ You must agree to continue.")
    elif email_exists(email):
        st.error("⚠️ An account with this email already exists.")
    else:
        user = create_user(name, email, password)
        st.session_state["user"] = user
        st.success("🎉 Account created successfully!")
        st.page_link("pages/3_Dashboard.py", label="➡️ Go to Dashboard")
        st.balloons()

st.markdown('</div>', unsafe_allow_html=True)

# Footer link
st.divider()
st.page_link("pages/1_Login.py", label="🔐 Already have an account? Login")
