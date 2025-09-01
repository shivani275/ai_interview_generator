import sqlite3
import os

DB_PATH = "data/app.db"   # database file will be inside your /data folder

def init_db():
    # make sure /data folder exists
    os.makedirs("data", exist_ok=True)

    # connect to DB
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    # --- Check if 'users' table exists and has wrong column ---
    cur.execute("PRAGMA table_info(users);")
    columns = [col[1] for col in cur.fetchall()]

    if columns and "password_hash" not in columns:
        print("⚠️ Old 'users' table detected (using 'password'). Dropping and recreating...")
        cur.execute("DROP TABLE IF EXISTS users")

    # --- Users Table ---
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL
    )
    """)

    # --- Question Sets Table ---
    cur.execute("""
    CREATE TABLE IF NOT EXISTS question_sets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """)

    # --- Questions Table ---
    cur.execute("""
    CREATE TABLE IF NOT EXISTS questions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        question TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """)

    # --- Login Activity Table (for streaks) ---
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


if __name__ == "__main__":
    init_db()
