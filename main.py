import sqlite3

def main():
    conn = sqlite3.connect('db\hauerDatabase.db')
    cursor = conn.cursor()

    if conn is not None:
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