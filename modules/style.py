import streamlit as st
import os
import base64
import mimetypes

def load_css():
    st.markdown(
        """
        <style>
        /* Reset */
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: "Segoe UI", sans-serif;
        }

        /* Main container */
        .block-container {
            background: #ffffff; /* solid white background */
            border-radius: 12px;
            padding: 2rem;
        }

        /* Reusable card */
        .glass-card {
            background: #f9fafb;
            border-radius: 12px;
            padding: 1.5rem;
            box-shadow: 0 4px 12px rgba(0,0,0,0.08);
            transition: transform 0.2s ease;
        }
        .glass-card:hover {
            transform: translateY(-3px);
        }

        /* Buttons */
        .stButton>button {
            background: linear-gradient(120deg, #667eea, #764ba2);
            color: #fff;
            border: none;
            padding: 0.7rem 1.4rem;
            border-radius: 8px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.25s ease;
        }
        .stButton>button:hover {
            background: linear-gradient(120deg, #764ba2, #667eea);
            transform: scale(1.05);
        }

        /* Inputs */
        .stTextInput>div>div>input,
        .stPassword>div>div>input {
            border-radius: 8px;
            border: 1px solid #ccc;
            padding: 0.6rem 1rem;
            background: #fff;
        }

        /* Checkbox */
        .stCheckbox>label {
            font-weight: 500;
            font-size: 0.95rem;
        }

        /* Metrics */
        .stMetric {
            background: #f3f4f6;
            border-radius: 10px;
            padding: 1rem;
            text-align: center;
            box-shadow: 0 2px 6px rgba(0,0,0,0.08);
        }
        [data-testid="stMetricValue"] {
            color: #111827 !important;
            font-weight: bold;
        }
        [data-testid="stMetricLabel"] {
            color: #374151 !important;
            font-weight: 500;
        }

        /* Sidebar */
        section[data-testid="stSidebar"] {
            background: #f9fafb;
            border-right: 1px solid #e5e7eb;
            padding: 1rem;
        }
        section[data-testid="stSidebar"] * {
            color: #111827 !important;
        }

        /* Headings */
        h1, h2, h3 {
            color: #1f2937 !important;
            font-weight: 700;
        }

        /* Body text */
        p, label, span {
            color: #374151 !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )


def set_bg(image_file: str):
    """Optional background setter. By default, dashboard uses solid white."""
    if os.path.exists(image_file):
        mime_type, _ = mimetypes.guess_type(image_file)
        if mime_type is None:
            mime_type = "image/png"
        with open(image_file, "rb") as f:
            data = f.read()
        encoded = base64.b64encode(data).decode()
        css = f"""
        <style>
        .stApp {{
            background: url("data:{mime_type};base64,{encoded}") no-repeat center center fixed !important;
            background-size: cover !important;
        }}
        </style>
        """
        st.markdown(css, unsafe_allow_html=True)
