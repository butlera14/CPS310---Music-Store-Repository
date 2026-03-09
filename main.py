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
        session_id INTEGER PRIMARY KEY AUTOINCREMENT,
        cashier_id INTEGER NOT NULL,
        date TEXT NOT NULL,
        start_time TEXT NOT NULL,
        end_time TEXT NOT NULL,
        start_balance REAL NOT NULL,
        end_balance REAL NOT NULL,
        status TEXT NOT NULL
    );
    """)

    # GIFT CARDS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS gift_cards (
        card_id INTEGER PRIMARY KEY AUTOINCREMENT,
        card_number INTEGER NOT NULL,
        card_pin INTEGER NOT NULL,
        balance REAL NOT NULL,
        expiration_date TEXT NOT NUL,
        status TEXT NOT NULL
    );
    """)

    # CUSTOMERS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
        first TEXT NOT NULL,
        middle_initial TEXT,
        last TEXT NOT NULL,
        phone INTEGER,
        email TEXT NOT NULL,
        news_letter INTEGER NOT NULL,
        status TEXT NOT NULL
    );
    """)

    # STUDENTS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        customer_id INTEGER PRIMARY KEY,
        instructor_id INTEGER NOT NULL,
        start_date TEXT NOT NULL,
        end_date TEXT,
        instrument TEXT,
        start_time TEXT NOT NULL,
        duration INTEGER NOT NULL,
        discount REAL,
        status TEXT NOT NULL
    );
    """)

    # REPAIRS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS repairs (
        repair_id INTEGER PRIMARY KEY AUTOINCREMENT,
        technician_id INTEGER NOT NULL,
        customer_id INTEGER NOT NULL,
        instrument_name TEXT,
        serial_number TEXT,
        brand TEXT,
        problem_description TEXT,
        repair_summary TEXT,
        labor_hours REAL,
        status TEXT NOT NULL
    );
    """)

    conn.commit

    print("Welcome to the Hauer Database!")

    cursor.close()
    conn.close()
main()