from database import create_tables
from employee import(add_employee, get_all_employees,
                      search_employee, delete_employee, get_all_email)

from payroll import(add_salary, get_employee_payroll,calculate_total_salary)

def main():
    create_tables()

    while True:
        print("\n--- Employee Management ---")
        print("1. Add Employee")
        print("2. View Employee")
        print("3. Search Employee")
        print("4. Add Salary")
        print("5. View Payroll")
        print("6. Calculate Total Salary")
        print("7. Check All Email")
        print("8. Delete Employee")
        print("9. Exit")

        choice = input("Choose option: ")

        try:
            if choice == "1":
                name = input("Employee name: ")
                department = input("Department: ")
                email = input("Email: ")
                print(add_employee(name, department,email))

            elif choice == "2":
                employees = get_all_employees()
                if not employees:
                    print("no employees found!")
                else:
                    for employee in employees:
                        print(employee)
        

            elif choice == "3":
                name = input("Search name: ")

                for employee in search_employee(name):
                    print(employee)
            elif choice == "4":
                employee_id = int(input("Employee ID: "))
                salary = float(input("Salary: "))
                month = input("Month (e.g. 2026-12):")

                print(add_salary(employee_id, salary, month))

            elif choice == "5":
                employee_id = int(input("Employee ID: "))
                records = get_employee_payroll(employee_id)

                for record in records:
                    print(record)

            elif choice == "6":
                employee_id  = int(input("Employee ID: "))
                total = calculate_total_salary(employee_id)

                print("Total Salary:", total)
            elif choice == "7":
                for email in get_all_email():
                    print(email)

            elif choice == "8":
                employee_id = int(input("Employee ID: "))
                print(delete_employee(employee_id))



            elif choice == "9":
                print("Goodbye!")
                break

            else:
                print("Invalid option")

        except ValueError:
            print("Please enter valid numeric value.")

if __name__ == "__main__":
    main()