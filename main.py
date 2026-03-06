import sqlite3
import os

def main():
    script_path = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(script_path, "HauerDB.db")

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    if conn is None:
        print("Failed to connect to the database.")
        return

    # EMPLOYEES
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
        first TEXT NOT NULL,
        middle_initial TEXT,
        last TEXT NOT NULL,
        phone INTERGER NOT NULL,
        email TEXT NOT NULL,
        date_of_birth TEXT NOT NULL,
        hourly_rate REAL NOT NULL,
        status TEXT NOT NULL
    );
    """)

    # INSTRUCTORS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS instructors (
        employee_id INTEGER PRIMARY KEY,
        bio TEXT NOT NULL,
        lesson_rate REAL NOT NULL,
        status TEXT NOT NULL
    );
    """)

    # TECHNICIANS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS technicians (
        employee_id INTEGER PRIMARY KEY,
        specialty TEXT NOT NULL,
        status TEXT NOT NULL
    );
    """)

    # CASHIERS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cashiers (
        employee_id INTEGER PRIMARY KEY,
        register_password TEXT NOT NULL,
        status TEXT NOT NULL
    );
    """)

    # RESTOCKER
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cashiers (
        employee_id INTEGER PRIMARY KEY,
        status TEXT NOT NULL
    );
    """)

    # REGISTER SESSIONS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS register_sessions (
        session_id INTEGER PRIMARY KEY,
        status TEXT NOT NULL
    );
    """)

    conn.commit

    print("Welcome to the Hauer Database!")

    cursor.close()
    conn.close()
main()