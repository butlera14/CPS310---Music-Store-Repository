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

    table = """
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE
    );
    """
    cursor.execute(table)
    conn.commit

    print("Welcome to the Hauer Database!")

    cursor.close()
    conn.close()
main()