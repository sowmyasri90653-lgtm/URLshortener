"""
db.py
SQLite helper for URL Shortener
"""

import sqlite3

DB_FILE = "urls.db"

def get_conn():
    return sqlite3.connect(DB_FILE)

def init_db():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            short TEXT UNIQUE NOT NULL,
            original TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def add_url(short, original):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO urls (short, original) VALUES (?, ?)", (short, original))
    conn.commit()
    conn.close()

def get_original(short):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT original FROM urls WHERE short = ?", (short,))
    row = cur.fetchone()
    conn.close()
    return row[0] if row else None

def list_urls():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT short, original FROM urls")
    rows = cur.fetchall()
    conn.close()
    return rows
