import sqlite3

DB_NAME = "vibepost.db"


def connect():
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    return conn


conn = connect()

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS posts(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    raw_text TEXT,
    vibe TEXT,
    caption TEXT,
    hashtags TEXT,
    style TEXT,
    image_prompt TEXT,
    reel_idea TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()


def save_post(data, raw_text):
    cursor.execute(
        """
        INSERT INTO posts
        (
            raw_text,
            vibe,
            caption,
            hashtags,
            style,
            image_prompt,
            reel_idea
        )
        VALUES (?,?,?,?,?,?,?)
        """,
        (
            raw_text,
            data["vibe"],
            data["caption"],
            ", ".join(data["hashtags"]),
            data["style"],
            data["image_prompt"],
            data["reel_idea"],
        ),
    )

    conn.commit()


def get_history():
    cursor.execute(
        "SELECT * FROM posts ORDER BY id DESC LIMIT 20"
    )

    return cursor.fetchall()