import sqlite3

DB_PATH = "specialists.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS specialists (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS symptom_rules (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            symptom_tag TEXT NOT NULL,
            specialist_id INTEGER NOT NULL,
            notes TEXT,
            FOREIGN KEY (specialist_id) REFERENCES specialists (id)
        )
    """)

    conn.commit()
    conn.close()
    print("Tables created successfully.")

def get_all_symptoms():
    # Every different symptom name in the rules, once each, in A to Z order.
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT symptom_tag FROM symptom_rules ORDER BY symptom_tag")
    rows = cursor.fetchall()
    conn.close()
    # Each row looks like ("chest pain",); keep only the text.
    return [row[0] for row in rows]

if __name__ == "__main__":
    create_tables()