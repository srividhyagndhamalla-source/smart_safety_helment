import sqlite3
from datetime import datetime

DB_FILE = "helmet_data.db"

def get_connection():
    conn = sqlite3.connect(DB_FILE, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        full_name TEXT,
        phone TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS emergency_contacts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        name TEXT,
        phone TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sms_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        contact_name TEXT,
        contact_phone TEXT,
        message TEXT,
        timestamp TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS accident_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        latitude REAL,
        longitude REAL,
        alert_sent INTEGER
    )
    """)

    conn.commit()
    conn.close()


def register_user(username, password, full_name, phone):
    conn = get_connection()
    conn.execute("INSERT INTO users (username,password,full_name,phone) VALUES (?,?,?,?)",
                 (username,password,full_name,phone))
    conn.commit()
    conn.close()

def login_user(username, password):
    conn = get_connection()
    user = conn.execute("SELECT * FROM users WHERE username=? AND password=?",
                        (username,password)).fetchone()
    conn.close()
    return dict(user) if user else None

def add_contact(user_id,name,phone):
    conn = get_connection()
    conn.execute("INSERT INTO emergency_contacts (user_id,name,phone) VALUES (?,?,?)",
                 (user_id,name,phone))
    conn.commit()
    conn.close()

def get_contacts(user_id):
    conn = get_connection()
    rows = conn.execute("SELECT * FROM emergency_contacts WHERE user_id=?",(user_id,)).fetchall()
    conn.close()
    return [dict(r) for r in rows]

def log_sms(user_id,name,phone,message):
    conn = get_connection()
    conn.execute("INSERT INTO sms_logs VALUES(NULL,?,?,?,?,?)",
                 (user_id,name,phone,message,datetime.now()))
    conn.commit()
    conn.close()

def update_alert(user_id):
    conn = get_connection()
    conn.execute("UPDATE accident_logs SET alert_sent=1 WHERE user_id=?",(user_id,))
    conn.commit()
    conn.close()
