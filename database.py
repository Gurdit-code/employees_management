import sqlite3

DB_NAME = "company.db" 

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON")
    # it enables foreign key checking in sqlite.
    return conn

def create_tables():
    conn = get_connection()

    try:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS employees(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            email TEXT NOT NULL
        ) """)
        # check existing employee columns
        columns = conn.execute("PRAGMA table_info(employees)"
                               ).fetchall()
        column_names = [column[1] for column in columns] 

        if "email" not in column_names:
            conn.execute("ALTER TABLE employees ADD COLUMN email TEXT")
        
        conn.execute("""
        CREATE TABLE IF NOT EXISTS payroll(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_id INTEGER NOT NULL,
            salary REAL NOT NULL,
            month TEXT NOT NULL,
            FOREIGN KEY(employee_id)REFERENCES employees(id),
            UNIQUE (employee_id, month)
        )""")

        conn.commit()
    finally:
        conn.close()

        
