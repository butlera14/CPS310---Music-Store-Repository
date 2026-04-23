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
    

    cursor.execute("""
        ALTER TABLE restock_orders ADD date TEXT NOT NULL;
    """)
    
    conn.commit()
    conn.close()
    cursor.close()
    
main()