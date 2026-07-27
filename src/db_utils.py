import sqlite3
import pandas as pd

DB_PATH = "patient_history.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER,
            glucose INTEGER,
            result TEXT,
            date TEXT
        )
    ''')
    conn.commit()
    conn.close()

def add_prediction(name, age, glucose, result, date):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO predictions (name, age, glucose, result, date)
        VALUES (?, ?, ?, ?, ?)
    ''', (name, age, glucose, result, date))
    conn.commit()
    conn.close()

def get_all_predictions():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM predictions ORDER BY id DESC", conn)
    conn.close()
    return df
