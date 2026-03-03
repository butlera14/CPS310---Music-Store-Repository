import sqlite

def main():
    conn = sqlite3.connect('HauerDatabase.db')
    cursor = conn.cursor()
