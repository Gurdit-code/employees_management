from database import get_connection

def add_employee(name, department,email):
    conn = get_connection()

    try:
        conn.execute(
            "INSERT INTO employees (name, department,email) VALUES(?, ?, ?)",
            (name,department,email)
            )
        conn.commit()
        return "Employee added successfully"

    except Exception as e:
        return f"Error:{e}"

    finally:
        conn.close()

def get_all_employees():
    conn = get_connection()

    try:
       cursor =  conn.execute("SELECT * FROM employees")
       return cursor.fetchall()
    finally:
        conn.close()

def search_employee(name):
    conn = get_connection()

    try:
        cursor = conn.execute("SELECT * FROM employees WHERE name LIKE ?",
                              (f"%{name}%",)
        )
        return cursor.fetchall()
    finally:
        conn.close()

def delete_employee(employee_id):
    conn = get_connection()

    try:
        cursor = conn.execute(
            "DELETE FROM WHERE id = ?",
            (employee_id,)
        )
        conn.commit()

        if cursor.rowcount == 0:
            return "Employee not found"

        return "Employee deleted"
    
    except Exception as e:
       return f"Error:{e}"


def get_all_email():
    conn = get_connection()
    try:
        cursor = conn.execute(
            "SELECT email FROM employees")
        return cursor.fetchall()
    finally:
        conn.close()




    