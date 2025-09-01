import streamlit as st
import plotly.graph_objects as go
import requests
from io import BytesIO
from PIL import Image
import sqlite3

# ==============================
# PAGE CONFIG
# ==============================
st.set_page_config(page_title="AI Interview Dashboard", layout="wide")

# Inject CSS for card styling
st.markdown("""
    <style>
        .card {
            padding: 20px;
            border-radius: 15px;
            background: #ffffff10;
            backdrop-filter: blur(10px);
            text-align: center;
            box-shadow: 0 4px 20px rgba(0,0,0,0.1);
        }
        .metric {
            font-size: 28px;
            font-weight: bold;
            margin-top: 5px;
        }
        .goal-card {
            padding: 20px;
            border-radius: 15px;
            background: linear-gradient(135deg, #6EE7B7, #3B82F6);
            color: white;
            text-align: center;
        }
        .goal-card h3 {
            margin: 0;
        }
    </style>
""", unsafe_allow_html=True)

# ==============================
# USER MOCK DATA (replace with DB fetch later)
# ==============================
user = {
    "id": 1,
    "name": "Shivani",
    "avatar": "assets/avatar.png"
}

# ==============================
# FETCH USER STATS
# ==============================
def fetch_user_stats(user_id: int):
    conn = sqlite3.connect("interview_prep.db")
    c = conn.cursor()

    # Ensure tables exist
    try:
        c.execute("SELECT COUNT(*) FROM questions")
        total_questions = c.fetchone()[0]
    except sqlite3.OperationalError:
        total_questions = 0

    try:
        c.execute("SELECT AVG(CASE WHEN is_correct=1 THEN 1.0 ELSE 0.0 END) FROM attempts")
        success_rate = c.fetchone()[0] or 0
    except sqlite3.OperationalError:
        success_rate = 0

    try:
        c.execute("SELECT date, COUNT(*) FROM attempts GROUP BY date ORDER BY date DESC LIMIT 5")
        raw_activity = c.fetchall()
        daily_activity = [{"date": d, "count": c} for d, c in raw_activity]
    except sqlite3.OperationalError:
        daily_activity = []

    conn.close()

    return {
        "total_questions": total_questions,
        "success_rate": f"{round(success_rate * 100, 2)}%",
        "streak_days": 3,         # TODO: replace with real logic
        "today_goal": 5,          # TODO: replace with user goal logic
        "daily_activity": daily_activity
    }

# ==============================
# SIDEBAR NAVIGATION
# ==============================
menu = st.sidebar.radio(
    "📌 Navigation",
    ["🏠 Dashboard", "🚀 Practice", "📝 Upcoming Features", "👤 Profile", "🚪 Logout"]
)

# ========================================================
# 🏠 DASHBOARD
# ========================================================
if menu == "🏠 Dashboard":
    stats = fetch_user_stats(user["id"])

    col1, col2 = st.columns([6, 1])
    with col1:
        st.markdown(f"<h1>📊 Welcome, {user['name']}!</h1>", unsafe_allow_html=True)
        st.caption("Your personalized interview prep workspace.")
    with col2:
        avatar_source = user.get("avatar", "assets/avatar.png")

        def load_avatar(src: str):
            try:
                if src.startswith("http"):
                    response = requests.get(src, timeout=5)
                    return Image.open(BytesIO(response.content))
                else:
                    return Image.open(src)
            except Exception:
                return None

        avatar_img = load_avatar(avatar_source)
        if avatar_img:
            st.image(avatar_img, width=60)
        else:
            st.markdown("👤")

    st.divider()

    # --------------------------
    # Quick Stats
    # --------------------------
    st.subheader("📈 Quick Stats")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
            <div class="card">
                <h4>Total Questions</h4>
                <div class="metric">{stats['total_questions']}</div>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
            <div class="card">
                <h4>Success Rate</h4>
                <div class="metric">{stats['success_rate']}</div>
            </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
            <div class="card">
                <h4>🔥 Current Streak</h4>
                <div class="metric">{stats['streak_days']} days</div>
            </div>
        """, unsafe_allow_html=True)

    st.divider()

    # --------------------------
    # Daily Activity Chart
    # --------------------------
    st.subheader("📊 Daily Practice Activity")

    if stats["daily_activity"]:
        dates = [d["date"] for d in stats["daily_activity"]]
        counts = [d["count"] for d in stats["daily_activity"]]

        fig = go.Figure(data=[
            go.Bar(x=dates, y=counts, marker=dict(color="#3B82F6"), name="Questions Practiced")
        ])
        fig.update_layout(
            xaxis_title="Date",
            yaxis_title="Questions",
            template="plotly_white",
            margin=dict(l=20, r=20, t=30, b=20),
            height=300
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No activity yet. Start practicing today!")

    st.divider()

    # --------------------------
    # Today’s Goal
    # --------------------------
    st.subheader("🎯 Today’s Goal")
    st.markdown(f"""
        <div class="goal-card">
            <h3>Practice {stats['today_goal']} Questions Today</h3>
            <p>Stay consistent to keep your streak alive! 🔥</p>
        </div>
    """, unsafe_allow_html=True)

# ========================================================
# 🚀 PRACTICE
# ========================================================
elif menu == "🚀 Practice":
    st.title("🚀 Practice Zone")
    st.write("This is where practice questions will appear.")

# ========================================================
# 📝 UPCOMING FEATURES
# ========================================================
elif menu == "📝 Upcoming Features":
    st.title("📝 Upcoming Features")
    st.write("Coming soon...")

# ========================================================
# 👤 PROFILE
# ========================================================
elif menu == "👤 Profile":
    st.title("👤 Profile Page")
    st.write("User details and settings.")

# ========================================================
# 🚪 LOGOUT
# ========================================================
elif menu == "🚪 Logout":
    st.success("You have logged out successfully!")
