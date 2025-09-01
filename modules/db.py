import sqlite3
import hashlib
from typing import Dict, Optional
import os

# ✅ Use a single database file
DB_PATH = "data/app.db"

# Ensure the folder exists
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

# -------------------------
# DB CONNECTION
# -------------------------
def get_connection():
    return sqlite3.connect(DB_PATH, check_same_thread=False)

# -------------------------
# INIT DB
# -------------------------
def init_db():
    conn = get_connection()
    cur = conn.cursor()

    # --- Users ---
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # --- Question Sets ---
    cur.execute("""
        CREATE TABLE IF NOT EXISTS question_sets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    """)

    # --- Questions ---
    cur.execute("""
        CREATE TABLE IF NOT EXISTS questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            question TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    """)

    # --- Logins (for streaks) ---
    cur.execute("""
        CREATE TABLE IF NOT EXISTS logins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            streak INTEGER DEFAULT 1,
            login_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    """)

    conn.commit()
    conn.close()
    print("✅ Database initialized at", DB_PATH)

# -------------------------
# PASSWORD HASHING
# -------------------------
def _hash(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

# -------------------------
# USER OPERATIONS
# -------------------------
def email_exists(email: str) -> bool:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT 1 FROM users WHERE email = ?", (email.lower(),))
    exists = cur.fetchone() is not None
    conn.close()
    return exists

def create_user(name: str, email: str, password: str) -> Dict:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
        (name.strip(), email.lower().strip(), _hash(password)),
    )
    conn.commit()
    user_id = cur.lastrowid
    conn.close()
    return {"id": user_id, "name": name.strip(), "email": email.lower().strip()}

def authenticate(email: str, password: str) -> Optional[Dict]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, name, email, password_hash FROM users WHERE email = ?",
        (email.lower().strip(),),
    )
    row = cur.fetchone()
    conn.close()
    if not row:
        return None
    uid, name, em, ph = row
    if ph == _hash(password):
        return {"id": uid, "name": name, "email": em}
    return None

# -------------------------
# USER STATS
# -------------------------
def get_user_stats(user_id: int) -> Dict:
    conn = get_connection()
    cur = conn.cursor()

    # --- Real DB queries ---
    cur.execute("SELECT COUNT(*) FROM question_sets WHERE user_id=?", (user_id,))
    sets_saved = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM questions WHERE user_id=?", (user_id,))
    questions_generated = cur.fetchone()[0]

    cur.execute("SELECT MAX(streak) FROM logins WHERE user_id=?", (user_id,))
    streak = cur.fetchone()[0] or 1

    # --- Daily activity (last 7 days) ---
    cur.execute("""
        SELECT DATE(created_at) as date, COUNT(*) as count
        FROM questions
        WHERE user_id = ?
        GROUP BY DATE(created_at)
        ORDER BY DATE(created_at) DESC
        LIMIT 7
    """, (user_id,))
    rows = cur.fetchall()

    # Convert to list of dicts (reverse for chronological order)
    daily_activity = [{"date": r[0], "questions_generated": r[1]} for r in rows][::-1]

    # --- Recent activity (last 5 entries) ---
    cur.execute("""
        SELECT question, created_at
        FROM questions
        WHERE user_id = ?
        ORDER BY created_at DESC
        LIMIT 5
    """, (user_id,))
    recent_rows = cur.fetchall()
    recent_activity = [
        {"action": f"Generated question: {r[0]}", "time": r[1]} for r in recent_rows
    ]

    conn.close()

    return {
        "sets_saved": sets_saved,
        "questions_generated": questions_generated,
        "streak": streak,
        "daily_activity": daily_activity,
        "recent_activity": recent_activity,
    }
