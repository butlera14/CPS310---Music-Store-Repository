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
        phone TEXT NOT NULL,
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
        status TEXT NOT NULL,
        FOREIGN KEY(employee_id) REFERENCES employees(employee_id)
    );
    """)

    # TECHNICIANS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS technicians (
        employee_id INTEGER PRIMARY KEY,
        specialty TEXT NOT NULL,
        status TEXT NOT NULL,
        FOREIGN KEY(employee_id) REFERENCES employees(employee_id)
    );
    """)

    # CASHIERS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cashiers (
        employee_id INTEGER PRIMARY KEY,
        register_password TEXT NOT NULL,
        status TEXT NOT NULL,
        FOREIGN KEY(employee_id) REFERENCES employees(employee_id)
    );
    """)

    # RESTOCKER
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS restockers (
        employee_id INTEGER PRIMARY KEY,
        status TEXT NOT NULL,
        FOREIGN KEY(employee_id) REFERENCES employees(employee_id)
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
        status TEXT NOT NULL,
        FOREIGN KEY(cashier_id) REFERENCES cashiers(employee_id)
    );
    """)

    # GIFT CARDS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS gift_cards (
        card_id INTEGER PRIMARY KEY AUTOINCREMENT,
        card_number TEXT NOT NULL UNIQUE,
        card_pin TEXT NOT NULL,
        balance REAL NOT NULL,
        expiration_date TEXT NOT NULL,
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
        phone TEXT,
        date_of_birth TEXT,
        email TEXT NOT NULL,
        news_letter INTEGER NOT NULL,
        status TEXT NOT NULL
    );
    """)

    # STUDENTS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        student_id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER NOT NULL,
        instructor_id INTEGER NOT NULL,
        start_date TEXT NOT NULL,
        end_date TEXT,
        instrument TEXT,
        start_time TEXT NOT NULL,
        duration INTEGER NOT NULL,
        discount REAL,
        status TEXT NOT NULL,
        FOREIGN KEY(customer_id) REFERENCES customers(customer_id),
        FOREIGN KEY(instructor_id) REFERENCES instructors(employee_id)
    );
    """)

    # REPAIRS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS repairs (
        repair_id INTEGER PRIMARY KEY AUTOINCREMENT,
        technician_id INTEGER NOT NULL,
        customer_id INTEGER NOT NULL,
        date TEXT NOT NULL,
        instrument_name TEXT,
        serial_number TEXT,
        brand TEXT,
        problem_description TEXT,
        repair_summary TEXT,
        labor_hours REAL,
        status TEXT NOT NULL,
        FOREIGN KEY(technician_id) REFERENCES technicians(employee_id),
        FOREIGN KEY(customer_id) REFERENCES customers(customer_id)
    );
    """)

    # SUPPLIERS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS suppliers (
        supplier_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT,
        phone TEXT,
        description TEXT,
        status TEXT NOT NULL
    );
    """)

    # PRODUCTS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY AUTOINCREMENT,
        supplier_id INTEGER NOT NULL,
        name TEXT NOT NULL,
        price REAL NOT NULL,
        description TEXT NOT NULL,
        quantity INTEGER NOT NULL,
        status TEXT NOT NULL,
        FOREIGN KEY(supplier_id) REFERENCES suppliers(supplier_id)
    );
    """)

    # TRANSACTIONS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
        cashier_id INTEGER NOT NULL,
        date TEXT NOT NULL,
        status TEXT NOT NULL,
        FOREIGN KEY(cashier_id) REFERENCES cashiers(employee_id)
    );
    """)

    # TRANSACTION ITEMS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS transaction_items (
        transaction_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
        transaction_id INTEGER NOT NULL,
        product_id INTEGER NOT NULL,
        quantity INTEGER NOT NULL,
        status TEXT NOT NULL,
        FOREIGN KEY(transaction_id) REFERENCES transactions(transaction_id),
        FOREIGN KEY(product_id) REFERENCES products(product_id)
    );
    """)

    # RESTOCK ORDERS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS restock_orders (
        restock_id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_id INTEGER NOT NULL,
        quantity INTEGER NOT NULL,
        details TEXT,
        status TEXT NOT NULL,
        FOREIGN KEY(product_id) REFERENCES products(product_id)
    );
    """)

    # PRACTICE ROOMS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS practice_rooms (
        room_id INTEGER PRIMARY KEY AUTOINCREMENT,
        room_number TEXT NOT NULL,
        status TEXT NOT NULL
    );
    """)

    # RESERVATIONS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS reservations (
        reservation_id INTEGER PRIMARY KEY AUTOINCREMENT,
        instructor_id INTEGER NOT NULL,
        room_id INTEGER NOT NULL,
        date TEXT NOT NULL,
        start_time TEXT NOT NULL,
        duration TEXT NOT NULL,
        status TEXT NOT NULL,
        FOREIGN KEY(instructor_id) REFERENCES instructors(employee_id),
        FOREIGN KEY(room_id) REFERENCES practice_rooms(room_id)
    );
    """)

    conn.commit()

    print("Welcome to the Hauer Database!")

    cursor.close()
    conn.close()
main()

