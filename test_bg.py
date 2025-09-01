import streamlit as st
import base64
import os

def set_bg(image_file: str):
    if not os.path.exists(image_file):
        st.error(f"❌ Background image not found: {image_file}")
        return

    with open(image_file, "rb") as f:
        data = f.read()
    encoded = base64.b64encode(data).decode()

    css = f"""
    <style>
    .stApp {{
        background: url("data:image/png;base64,{encoded}") no-repeat center center fixed !important;
        background-size: cover !important;
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)


# ------------------------
st.set_page_config(page_title="BG Test", layout="wide")

# ✅ Build dynamic absolute path (works everywhere)
current_dir = os.path.dirname(os.path.abspath(__file__))
image_path = os.path.join(current_dir, "assets", "dashboard.jpeg")

# ✅ Use dynamic path instead of hardcoded string
set_bg("assets/dashboard.jpeg")

st.title("✅ Background Test")
st.write("If you see this text but no image, then the path is wrong or image looks blank.")
