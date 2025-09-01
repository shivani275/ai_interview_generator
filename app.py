import streamlit as st
import base64
from pathlib import Path
from modules.style import load_css

# --- Load custom CSS ---
load_css()

# --- Background function ---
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
    .block-container {{
        background: rgba(255, 255, 255, 0.85);
        border-radius: 16px;
        padding: 2rem;
        box-shadow: 0px 4px 20px rgba(0,0,0,0.15);
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

# --- Call it ONCE (choose your image) ---
set_bg("assets/background.jpeg")
# OR set_bg("assets/dashboard.jpeg")

# --- Extra custom CSS ---
st.markdown(
    """
    <style>
     /* Dark overlay behind everything */
    .stApp::before {
        content: "";
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0, 0, 0, 0.45);  /* Dark transparent layer */
        z-index: -1;
    }

    /* Make sure all main text is visible */
    h1, h2, h3, h4, h5, h6, p, li, .stMarkdown, .stSubheader {
        color: #222 !important;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: rgba(255, 255, 255, 0.9);
        backdrop-filter: blur(10px);
    }

    /* Hero section */
    .hero {
        padding: 3rem 2rem; 
        border-radius: 1.5rem; 
        backdrop-filter: blur(12px);
        background: rgba(255,255,255,0.75);
        box-shadow: 0px 6px 20px rgba(0,0,0,0.08);
        transition: 0.3s ease-in-out;
    }
    .hero:hover {
        transform: translateY(-3px);
        box-shadow: 0px 10px 25px rgba(0,0,0,0.15);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- DB Init ---
try:
    from modules.db import init_db
    init_db()
except Exception as e:
    st.warning(f"DB init warning: {e}")

# --- Session Check ---
user = st.session_state.get("user", None)

# --- Main Content ---
col1, col2 = st.columns([1.1, 1])

with col1:
    st.markdown(
        """
        <div class="hero">
        <h1>AI Interview Question Generator</h1>
        <h3>Personalized questions • Answer evaluation • Mock interviews</h3>
        <p>Upload your resume or pick a role, and let AI craft targeted questions. 
        Practice with instant feedback, difficulty ratings, and exportable study notes.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

if user:
    st.success(f"Welcome back, {user['name']}! Ready to continue?")
    if st.button("➡️ Go to Dashboard"):
        st.switch_page("pages/3_Dashboard.py")
else:
    c1, c2 = st.columns(2)
    with c1:
        if st.button("🔐 Login", help="Already have an account?"):
            st.switch_page("pages/1_Login.py")
    with c2:
        if st.button("✨ Create an account", help="New here? Sign up in seconds"):
            st.switch_page("pages/2_Signup.py")

with col2:
    st.subheader("Why this app?")
    st.write(
        "- Resume & JD-based personalized questions\n"
        "- AI answer evaluation (text/voice)\n"
        "- Difficulty estimator & filters\n"
        "- Gamified progress & challenges\n"
        "- Export with smart study notes"
    )

    m1, m2, m3 = st.columns(3)
    m1.metric("Users", "1k+", "+12 this week")
    m2.metric("Questions Generated", "25k", "+430 today")
    m3.metric("Avg. Session", "14 min", "+5%")

st.divider()
st.caption("© 2025 AI Interview Assistant • Built with Streamlit and SQLite.")
