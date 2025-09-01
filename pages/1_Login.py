import streamlit as st
import sqlite3
import base64
from modules.db import authenticate, init_db
from modules.style import load_css

# --- Background setup ---
def set_bg(image_file: str):
    with open(image_file, "rb") as f:
        data = f.read()
    encoded = base64.b64encode(data).decode()
    css = f"""
    <style>
    .stApp {{
        background: url("data:image/jpeg;base64,{encoded}") no-repeat center center fixed;
        background-size: cover;
    }}

    /* Dark overlay */
    .stApp::before {{
        content: "";
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0, 0, 0, 0.45);
        z-index: -1;
    }}

    /* Glass card effect */
    .glass-card {{
        background: rgba(255, 255, 255, 0.85);
        padding: 2rem;
        border-radius: 16px;
        box-shadow: 0px 6px 20px rgba(0, 0, 0, 0.15);
        backdrop-filter: blur(10px);
    }}

    h1, h2, h3, h4, h5, h6, p, li, .stMarkdown, .stSubheader {{
        color: #222 !important;
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

# --- Page config (always first) ---
st.set_page_config(page_title="Login • AI Interview Assistant", page_icon="🔐")

# Apply background
load_css()
set_bg("assets/loginbg.jpeg")

# Initialize DB 
try:
    init_db()
except Exception as e:
    st.warning(f"DB init warning: {e}")   

# --- Login Page Content ---
st.markdown('<div class="glass-card">', unsafe_allow_html=True)

# Page header
st.title("🔐 Login")
st.caption("Welcome back! Sign in to continue.")

# Login form
with st.form("login_form", clear_on_submit=False):
    email = st.text_input("Email", placeholder="you@example.com")
    password = st.text_input("Password", type="password")
    submitted = st.form_submit_button("Login")

# Form submission handling
if submitted:
    user = authenticate(email, password)
    if user:
        st.session_state["user"] = user
        st.success(f"✅ Logged in as {user['name']}")
        st.page_link("pages/3_Dashboard.py", label="➡️ Continue to Dashboard")
        st.balloons()
    else:
        st.error("❌ Invalid email or password.")

st.markdown('</div>', unsafe_allow_html=True)

# Footer link
st.divider()
if st.button("✨ Create a new account"):
    st.switch_page("pages/2_Signup.py")
