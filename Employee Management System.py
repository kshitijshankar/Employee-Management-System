''' Details about this Program what to be included in all the section 
1. Add Employee
    - Employee ID
    - Employee Name
    - Employee Department
    - Employee Designation
    - Employee Email
    - Employee Monthly Salary

2. View All Employees
    - Display Employee ID
    - Display Employee Name
    - Display Employee Department
    - Display Employee Designation
    - Display Employee Email
    - Display Employee Salary
    - Total Number of Employees

3. Search Employee
    - Employee ID
    - Search Employee Details
    - Display Employee Information

4. Update Employee Salary
    - Employee ID
    - Employee Name
    - Current Salary
    - New Salary
    - Updated Salary

5. Remove Employee
    - Employee ID
    - Employee Name
    - Employee Department
    - Confirm Employee Removal

6. Payroll Summary
    - Total Number of Employees
    - Total Monthly Salary Expenditure
    - Total Annual Salary Expenditure
    - Average Employee Salary
    - Highest Employee Salary
    - Highest Paid Employee
    - Lowest Employee Salary
    - Lowest Paid Employee

7. Exit
    - Close Employee Management System
'''
# ============================================================
#             👨‍💼 EMPLOYEE MANAGEMENT SYSTEM
#                  HR MANAGEMENT DASHBOARD
# ============================================================

# We have Imported time Function cuz its running too fast 

import time

# ============================================================
# 1. 👥 EMPLOYEE DATA
# ============================================================
# [Employee ID, Name, Department, Designation, Email, Salary]

employees = [
    ["E001", "Rahul Sharma", "IT", "Data Analyst", "rahul@gmail.com", 45000],
    ["E002", "Priya Singh", "HR", "HR Executive", "priya@gmail.com", 50000],
    ["E003", "Amit Kumar", "Finance", "Accountant", "amit@gmail.com", 35000],
    ["E004", "Sneha Verma", "IT", "Python Developer", "sneha@gmail.com", 60000],
    ["E005", "Rohan Mehta", "Marketing", "Marketing Manager", "rohan@gmail.com", 55000]
]


# ============================================================
# 2. ➕ ADD EMPLOYEE
# ============================================================

def add_employee():

    print("\n" + "=" * 55)
    print("              ➕ ADD NEW EMPLOYEE")
    print("=" * 55)

    employee_id = input("🆔 Enter Employee ID: ").strip().upper()

    # Check whether employee ID already exists
    for employee in employees:
        if employee[0] == employee_id:
            print("\n❌ Employee ID already exists!")
            return

    employee_name = input("👤 Enter Employee Name: ").strip()
    department = input("🏢 Enter Department: ").strip()
    designation = input("💼 Enter Designation: ").strip()
    email = input("📧 Enter Email Address: ").strip()

    # Salary validation
    try:
        salary = float(input("💰 Enter Monthly Salary: "))

        if salary <= 0:
            print("\n❌ Salary must be greater than zero.")
            return

    except ValueError:
        print("\n❌ Please enter a valid salary.")
        return

    # Create new employee record
    new_employee = [
        employee_id,
        employee_name,
        department,
        designation,
        email,
        salary
    ]

    employees.append(new_employee)

    print("\n✅ Employee added successfully!")
    print("🎉 Welcome to the organization,", employee_name)


# ============================================================
# 3. 👥 VIEW ALL EMPLOYEES
# ============================================================

def view_employee():

    print("\n" + "=" * 70)
    print("                    👥 EMPLOYEE DIRECTORY")
    print("=" * 70)

    if len(employees) == 0:
        print("❌ No employee records available.")

    else:
        print("📊 Total Employees:", len(employees))
        print("-" * 70)

        for employee in employees:

            print("🆔 Employee ID :", employee[0])
            print("👤 Name        :", employee[1])
            print("🏢 Department  :", employee[2])
            print("💼 Designation :", employee[3])
            print("📧 Email       :", employee[4])
            print("💰 Salary      : ₹{:,.2f}".format(employee[5]))

            print("-" * 70)


# ============================================================
# 4. 🔍 SEARCH EMPLOYEE
# ============================================================

def search_employee():

    print("\n" + "=" * 55)
    print("                 🔍 SEARCH EMPLOYEE")
    print("=" * 55)

    employee_id = input("🆔 Enter Employee ID: ").strip().upper()

    employee_found = False

    for employee in employees:

        if employee[0] == employee_id:

            print("\n✅ Employee Record Found!")
            print("-" * 45)

            print("🆔 Employee ID :", employee[0])
            print("👤 Name        :", employee[1])
            print("🏢 Department  :", employee[2])
            print("💼 Designation :", employee[3])
            print("📧 Email       :", employee[4])
            print("💰 Salary      : ₹{:,.2f}".format(employee[5]))

            employee_found = True
            break

    if employee_found == False:
        print("\n❌ Employee not found!")


# ============================================================
# 5. 💰 UPDATE EMPLOYEE SALARY
# ============================================================

def update_salary():

    print("\n" + "=" * 55)
    print("               💰 UPDATE EMPLOYEE SALARY")
    print("=" * 55)

    employee_id = input("🆔 Enter Employee ID: ").strip().upper()

    employee_found = False

    for employee in employees:

        if employee[0] == employee_id:

            employee_found = True

            print("\n👤 Employee Name:", employee[1])
            print("💰 Current Salary: ₹{:,.2f}".format(employee[5]))

            try:
                new_salary = float(input("\n💵 Enter New Salary: "))

                if new_salary <= 0:
                    print("\n❌ Salary must be greater than zero.")
                    return

            except ValueError:
                print("\n❌ Please enter a valid salary.")
                return

            employee[5] = new_salary

            print("\n✅ Salary updated successfully!")
            print("💰 New Salary: ₹{:,.2f}".format(new_salary))

            break

    if employee_found == False:
        print("\n❌ Employee not found!")


# ============================================================
# 6. ❌ REMOVE EMPLOYEE
# ============================================================

def remove_employee():

    print("\n" + "=" * 55)
    print("                ❌ REMOVE EMPLOYEE")
    print("=" * 55)

    employee_id = input("🆔 Enter Employee ID: ").strip().upper()

    employee_found = False

    for employee in employees:

        if employee[0] == employee_id:

            employee_found = True

            print("\n👤 Employee Name:", employee[1])
            print("🏢 Department:", employee[2])

            confirmation = input(
                "\n⚠️ Are you sure you want to remove this employee? (yes/no): "
            ).strip().lower()

            if confirmation == "yes":

                employees.remove(employee)

                print("\n✅ Employee removed successfully!")

            else:
                print("\n↩️ Employee removal cancelled.")

            break

    if employee_found == False:
        print("\n❌ Employee not found!")


# ============================================================
# 7. 📊 PAYROLL SUMMARY
# ============================================================

def payroll_summary():

    print("\n" + "=" * 60)
    print("                  📊 PAYROLL SUMMARY")
    print("=" * 60)

    if len(employees) == 0:

        print("❌ No employee records available.")

    else:

        total_employees = len(employees)

        total_salary = 0

        highest_salary = employees[0][5]
        lowest_salary = employees[0][5]

        highest_paid = employees[0][1]
        lowest_paid = employees[0][1]

        # Calculate payroll details
        for employee in employees:

            salary = employee[5]

            total_salary += salary

            if salary > highest_salary:
                highest_salary = salary
                highest_paid = employee[1]

            if salary < lowest_salary:
                lowest_salary = salary
                lowest_paid = employee[1]

        average_salary = total_salary / total_employees

        print("👥 Total Employees       :", total_employees)

        print("💰 Monthly Payroll       : ₹{:,.2f}".format(total_salary))

        print("📅 Annual Payroll        : ₹{:,.2f}".format(total_salary * 12))

        print("📈 Average Salary        : ₹{:,.2f}".format(average_salary))

        print("🏆 Highest Salary        : ₹{:,.2f}".format(highest_salary))

        print("👤 Highest Paid Employee :", highest_paid)

        print("📉 Lowest Salary         : ₹{:,.2f}".format(lowest_salary))

        print("👤 Lowest Paid Employee  :", lowest_paid)

        print("-" * 60)

        print("🎉 Payroll summary generated successfully!")


# ============================================================
# 8. 🏠 MAIN DASHBOARD
# ============================================================

# Main Program 

while True:

    # Print options 
    
    print("\n\n")

    print("=" * 65)
    print("              👨‍💼 EMPLOYEE MANAGEMENT SYSTEM")
    print("                    🏢 HR DASHBOARD")
    print("=" * 65)

    print("  1. ➕ Add New Employee")
    print("  2. 👥 View All Employees")
    print("  3. 🔍 Search Employee")
    print("  4. 💰 Update Employee Salary")
    print("  5. ❌ Remove Employee")
    print("  6. 📊 Payroll Summary")
    print("  7. 🚪 Exit")

    print("=" * 65)

    # What user wants to do 
    
    choice = input("\n👉 Enter Your Choice (1-7): ").strip()


    # Check For Options 
    # Option 1
    if choice == "1":
        add_employee()

    # Option 2
    elif choice == "2":
        view_employee()

    # Option 3
    elif choice == "3":
        search_employee()

    # Option 4
    elif choice == "4":
        update_salary()

    # Option 5
    elif choice == "5":
        remove_employee()

    # Option 6
    elif choice == "6":
        payroll_summary()

    # Option 7
    elif choice == "7":

        print("\n" + "=" * 55)
        print("       👋 THANK YOU FOR USING HR DASHBOARD!")
        print("            🚀 Have a Great Day!")
        print("=" * 55)

        break

    # Invalid option
    else:

        print("\n❌ Invalid Choice!")

        print("⚠️ Please enter a number between 1 and 7.")

    time.sleep(5)
