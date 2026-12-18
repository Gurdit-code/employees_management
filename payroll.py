from database import get_connection
import sqlite3
def add_salary(employee_id, salary, month):

    conn = get_connection()

    try:
        conn.execute(
            """INSERT INTO payroll (employee_id, salary, month)
            VALUES (?, ?, ?)
            """,
            (employee_id, salary, month)
        )
        conn.commit()
        return "Salary record added"

    except sqlite3.IntegrityError as e:
        return f"Database error: {e}"

    finally:
        conn.close()

def get_employee_payroll(employee_id):
    conn = get_connection()

    try:
      cursor =   conn.execute(
            """SELECT employees.name, payroll.salary, payroll.month
            FROM payroll
            JOIN employees 
            ON employees.id == payroll.employee_id
            WHERE employees.id = ?
            """,
            (employee_id,)
        )
      return cursor.fetchall()
    finally:
       conn.close()

def calculate_total_salary(employee_id):
    conn = get_connection()

    try:
        cursor = conn.execute(
            """SELECT SUM(salary)
               FROM payroll
               WHERE employee_id = ?""",
               (employee_id,)
        )
        result =  cursor.fetchone()

        return result[0] or 0
    finally:
        conn.close()

        

