import sqlite3

conn = sqlite3.connect("database/predictions.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_name TEXT,
    age INTEGER,
    glucose REAL,
    bmi REAL,
    prediction TEXT,
    probability REAL,
    date TEXT
)
""")
conn.commit()

def save_prediction(patient_name, age, glucose, bmi, prediction, probability, date):
    cursor.execute("""
        INSERT INTO predictions
        (patient_name, age, glucose, bmi, prediction, probability, date)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (patient_name, age, glucose, bmi, prediction, probability, date))
    conn.commit()

def get_predictions():
    cursor.execute("SELECT * FROM predictions ORDER BY id DESC")
    return cursor.fetchall()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE
)
""")
conn.commit()

def register_user(username):
    try:
        cursor.execute(
            "INSERT INTO users(username) VALUES(?)",
            (username,)
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False

def login_user(username):
    cursor.execute(
        "SELECT * FROM users WHERE username=?",
        (username,)
    )
    return cursor.fetchone()