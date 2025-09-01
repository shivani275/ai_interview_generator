import streamlit as st
import sqlite3
from datetime import datetime
import random

# --- Import your AI question generator ---
# Assuming you already have a function like: generate_question(category)
# If it's in another file (e.g. utils.py or generator.py), import it:
# from generator import generate_question

# Dummy fallback if not imported yet
def generate_question(category="general"):
    sample_questions = [
        "Explain the difference between supervised and unsupervised learning.",
        "What is overfitting and how can you prevent it?",
        "How does a decision tree algorithm work?",
        "What are the key differences between SQL and NoSQL databases?",
        "Explain the concept of normalization in databases."
    ]
    return random.choice(sample_questions)


# --- Function to log question practice ---
def log_question(user_id, question_text, answer_text):
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute("""
        INSERT INTO questions (user_id, question, answer, practiced_at)
        VALUES (?, ?, ?, ?)
    """, (user_id, question_text, answer_text, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()


# --- Practice Page ---
def practice_page(user):
    st.title("🎯 Practice Questions")

    # Category selector
    category = st.selectbox(
        "📌 Choose a topic",
        ["General", "AI/ML", "Data Structures", "Databases", "System Design"]
    )

    if st.button("Generate Question"):
        question = generate_question(category)
        st.session_state["current_question"] = question

    # Display generated question
    if "current_question" in st.session_state:
        st.subheader("Your Question")
        st.write(st.session_state["current_question"])

        # Answer box
        answer = st.text_area("✍️ Write your answer here...")

        if st.button("Submit Answer"):
            log_question(user["id"], st.session_state["current_question"], answer)
            st.success("✅ Answer submitted and saved in Dashboard!")
            del st.session_state["current_question"]


# --- Call function (simulate login user for now) ---
if "user" not in st.session_state:
    st.session_state["user"] = {"id": 1, "name": "Test User"}  # Replace with actual login
practice_page(st.session_state["user"])
