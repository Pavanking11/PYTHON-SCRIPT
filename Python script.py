# Employee Management System (EMS)

# Step 1 - Data Storage
employees = {
    101: {'name': 'Satya', 'age': 27, 'department': 'HR', 'salary': 50000},
    102: {'name': 'Ravi', 'age': 30, 'department': 'IT', 'salary': 65000},
    103: {'name': 'Priya', 'age': 25, 'department': 'Finance', 'salary': 55000}
}

# Step 3 - Add Employee Function
def add_employee():
    try:
        emp_id = int(input("Enter Employee ID: "))
        if emp_id in employees:
            print("Employee ID already exists. Please use a unique ID.")
            return

        name = input("Enter Employee Name: ").strip()
        age = int(input("Enter Employee Age: "))
        department = input("Enter Employee Department: ").strip()
        salary = float(input("Enter Employee Salary: "))

        employees[emp_id] = {
            'name': name,
            'age': age,
            'department': department,
            'salary': salary
        }
        print("Employee added successfully.")
    except ValueError:
        print("Invalid input. Please enter correct data types.")

# Step 4 - View All Employees
def view_employees():
    if not employees:
        print("No employees available.")
        return
    
    print("\n" + "-"*55)
    print(f"{'ID':<6}{'Name':<15}{'Age':<6}{'Department':<15}{'Salary':<10}")
    print("-"*55)
    for emp_id, details in employees.items():
        print(f"{emp_id:<6}{details['name']:<15}{details['age']:<6}{details['department']:<15}{details['salary']:<10}")
    print("-"*55)

# Step 5 - Search Employee
def search_employee():
    try:
        emp_id = int(input("Enter Employee ID to search: "))
        if emp_id in employees:
            details = employees[emp_id]
            print("\nEmployee Found:")
            print(f"ID: {emp_id}")
            print(f"Name: {details['name']}")
            print(f"Age: {details['age']}")
            print(f"Department: {details['department']}")
            print(f"Salary: {details['salary']}")
        else:
            print("Employee not found.")
    except ValueError:
        print("Invalid input. Please enter a valid ID.")

# Step 2 - Main Menu
def main_menu():
    while True:
        print("\n===== Employee Management System =====")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search for Employee")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == '1':
            add_employee()
        elif choice == '2':
            view_employees()
        elif choice == '3':
            search_employee()
        elif choice == '4':
            print("Thank you for using the Employee Management System.")
            break
        else:
            print("Invalid choice. Please try again.")

# Run the program
if __name__ == "__main__":
    main_menu()
