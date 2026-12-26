# 👨‍💼 Employee Management System

### A Console-Based HR & ERP Management Application Built with Python

Manage employee records, departments, designations, salary updates and
payroll summaries through a simple menu-driven application.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Project](https://img.shields.io/badge/Project-Employee%20Management%20System-purple)
![Domain](https://img.shields.io/badge/Domain-HR%20%7C%20ERP-teal)
![Interface](https://img.shields.io/badge/Interface-Console%20Based-lightgrey)
![Status](https://img.shields.io/badge/Status-Portfolio%20Project-orange)
:::

------------------------------------------------------------------------

## 📌 Project Overview

The **Employee Management System (EMS)** is a beginner-friendly Python
project designed to manage basic employee and payroll activities. It
provides a menu-driven interface through which an administrator can add
employees, view employee records, search for an employee, update salary
details, remove employee records and generate a payroll summary.

The project follows an **HR/ERP-inspired workflow** by bringing common
employee administration activities together in one application.

The application uses Python functions to organize each operation and a
nested Python list to store employee records while the program is
running.

This project demonstrates core Python programming concepts such as
variables, lists, functions, loops, conditional statements, user input,
validation, searching, updating and basic calculations.

> **Important:** This version is a console-based learning project.
> Employee data is stored in a Python list in memory, so changes are not
> saved after the program is closed. It is ERP-inspired in its workflow
> and presentation, but it is not a production ERP platform or a
> database-backed application.

------------------------------------------------------------------------

## 🎯 Project Objectives

-   Build a menu-driven Employee Management System using Python.
-   Add and maintain employee information.
-   Store employee ID, name, department, designation, email and monthly
    salary.
-   View and search employee records.
-   Update employee salary details.
-   Remove employee records with confirmation.
-   Calculate monthly and annual payroll expenditure.
-   Identify the highest-paid and lowest-paid employees.
-   Practise modular programming using separate functions for each
    operation.

------------------------------------------------------------------------

## ✨ Key Features

  -----------------------------------------------------------------------
  Module                              Description
  ----------------------------------- -----------------------------------
  ➕ **Add Employee**                 Add a new employee with ID, name,
                                      department, designation, email and
                                      monthly salary. Checks for an
                                      existing employee ID and validates
                                      that salary is a valid positive
                                      number.

  👥 **View All Employees**           Display all employee records,
                                      including contact and salary
                                      details, along with the total
                                      employee count.

  🔍 **Search Employee**              Search for an employee using their
                                      Employee ID and display the
                                      matching record.

  💰 **Update Employee Salary**       Find an employee by ID, show their
                                      current salary and update it after
                                      validating the new salary.

  ❌ **Remove Employee**              Display the employee's name and
                                      department, then ask for
                                      confirmation before removing the
                                      record.

  📊 **Payroll Summary**              Calculate employee count, total
                                      monthly and annual salary
                                      expenditure, average salary,
                                      highest salary and lowest salary,
                                      including the names of the highest-
                                      and lowest-paid employees.

  🚪 **Exit**                         Close the application.
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 🧰 Technology Stack

  Technology             Purpose
  ---------------------- ---------------------------------------------
  **Python 3**           Main programming language
  **Python Lists**       Store employee records in memory
  **Python Functions**   Organize each employee-management operation
  **`time` module**      Add a short pause after menu operations

No third-party Python packages are required by the current version.

------------------------------------------------------------------------

## 🏗️ Application Workflow

``` text
              ┌────────────────────────────┐
              │  Employee Management       │
              │        System              │
              └─────────────┬──────────────┘
                            │
                            ▼
                  ┌──────────────────┐
                  │    Main Menu     │
                  └─────────┬────────┘
                            │
       ┌────────────┬───────┼────────┬──────────────┐
       │            │       │        │              │
       ▼            ▼       ▼        ▼              ▼
  Add Employee  View All  Search  Update Salary  Remove
                Employees Employee               Employee
       │            │       │        │              │
       └────────────┴───────┴────────┴──────────────┘
                            │
                            ▼
                  ┌──────────────────┐
                  │ Payroll Summary  │
                  └─────────┬────────┘
                            │
                            ▼
                       Exit System
```

### Main Menu

When the program starts, the user is shown the following options:

``` text
=================================================================
              👨‍💼 EMPLOYEE MANAGEMENT SYSTEM
                       🏢 HR DASHBOARD
=================================================================
  1. ➕ Add New Employee
  2. 👥 View All Employees
  3. 🔍 Search Employee
  4. 💰 Update Employee Salary
  5. ❌ Remove Employee
  6. 📊 Payroll Summary
  7. 🚪 Exit
=================================================================

👉 Enter Your Choice (1-7):
```

------------------------------------------------------------------------

## 🗂️ Employee Data Structure

The application stores employee details in a nested list. Each employee
record contains six fields:

``` python
[Employee ID, Name, Department, Designation, Email, Monthly Salary]
```

### Sample Employee Records

``` python
employees = [
    ["E001", "Rahul Sharma", "IT", "Data Analyst", "rahul@gmail.com", 45000],
    ["E002", "Priya Singh", "HR", "HR Executive", "priya@gmail.com", 50000],
    ["E003", "Amit Kumar", "Finance", "Accountant", "amit@gmail.com", 35000],
    ["E004", "Sneha Verma", "IT", "Python Developer", "sneha@gmail.com", 60000],
    ["E005", "Rohan Mehta", "Marketing", "Marketing Manager", "rohan@gmail.com", 55000]
]
```

### Employee Record Fields

    Position Field            Example
  ---------- ---------------- -----------------
           1 Employee ID      `E001`
           2 Employee Name    Rahul Sharma
           3 Department       IT
           4 Designation      Data Analyst
           5 Email            rahul@gmail.com
           6 Monthly Salary   `45000`

------------------------------------------------------------------------

## 📊 Payroll Summary

The Payroll Summary module calculates key salary metrics using the
employee records currently stored in the program.

  -----------------------------------------------------------------------
  Metric                              Description
  ----------------------------------- -----------------------------------
  Total Employees                     Number of employee records

  Monthly Payroll                     Sum of all monthly salaries

  Annual Payroll                      Monthly payroll multiplied by 12

  Average Salary                      Total monthly payroll divided by
                                      employee count

  Highest Salary                      Highest monthly salary in the
                                      employee list

  Highest Paid Employee               Name of the employee receiving the
                                      highest salary

  Lowest Salary                       Lowest monthly salary in the
                                      employee list

  Lowest Paid Employee                Name of the employee receiving the
                                      lowest salary
  -----------------------------------------------------------------------

### Example Output Based on the Initial Records

The following figures are calculated from the five sample employees
included in the source code:

  Payroll Metric              Sample Result
  ------------------------- ---------------
  Total Employees                         5
  Total Monthly Salary            ₹2,45,000
  Total Annual Salary            ₹29,40,000
  Average Employee Salary           ₹49,000
  Highest Employee Salary           ₹60,000
  Highest Paid Employee         Sneha Verma
  Lowest Employee Salary            ₹35,000
  Lowest Paid Employee           Amit Kumar

These figures will change when employee records or salaries are added,
updated or removed during a program session.

------------------------------------------------------------------------

## 📁 Repository Structure

A suggested GitHub repository structure is shown below. Add your actual
screenshots to the `screenshots/` folder using the filenames listed
here.

``` text
Employee-Management-System/
│
├── README.md
├── Employee Management System Using Python.py
│
├── screenshots/
│   ├── dashboard.png
│   ├── main_menu.png
│   ├── add_employee.png
│   ├── view_employees.png
│   ├── search_employee.png
│   ├── update_salary.png
│   ├── remove_employee.png
│   └── payroll_summary.png
│
└── .gitignore
```

The screenshot filenames are suggested names. Add the corresponding
image files to the repository before expecting them to display in the
README.

------------------------------------------------------------------------

## ⚙️ Installation and Setup

### Prerequisites

-   Python 3 installed on your computer.
-   Git installed (optional, for uploading the project to GitHub).

Check your Python installation:

``` bash
python --version
```

### 1. Clone the Repository

Replace `YOUR-USERNAME` with your GitHub username.

``` bash
git clone https://github.com/YOUR-USERNAME/Employee-Management-System.git
```

### 2. Open the Project Folder

``` bash
cd Employee-Management-System
```

### 3. Run the Python File

Use the filename exactly as it appears in your repository:

``` bash
python "Employee Management System Using Python.py"
```

On some Windows installations, you may need:

``` bash
py "Employee Management System Using Python.py"
```

------------------------------------------------------------------------

## ▶️ How to Use the Application

1.  Run the Python file.
2.  Select an option from the main menu by entering a number from `1` to
    `7`.
3.  Follow the prompts displayed in the terminal.
4.  Enter the requested employee information or Employee ID.
5.  Review the result displayed by the selected operation.
6.  Select another menu option to continue managing employee records.
7.  Select option `7` to exit the application.

### Example: Add an Employee

-   Select option `1` --- Add New Employee.
-   Enter a unique Employee ID.
-   Enter the employee's name, department, designation and email
    address.
-   Enter a valid monthly salary greater than zero.
-   The new employee record is added to the employee list.

### Example: Update Employee Salary

-   Select option `4` --- Update Employee Salary.
-   Enter the Employee ID.
-   Review the employee name and current salary displayed.
-   Enter a valid new salary greater than zero.
-   The program updates the employee's salary and displays the updated
    amount.

### Example: Remove an Employee

-   Select option `5` --- Remove Employee.
-   Enter the Employee ID.
-   Review the employee's name and department.
-   Confirm the removal by entering `yes`, or cancel by entering another
    response.
-   The employee record is removed only when the confirmation is `yes`.

------------------------------------------------------------------------

## 🖼️ Screenshots

Add screenshots of the actual program output to the `screenshots/`
directory. The following sections show where each screenshot can be
placed.

### 1. ERP Dashboard

![ERP Dashboard](screenshots/dashboard.png)

### 2. Main Menu

![Main Menu](screenshots/main_menu.png)

### 3. Add Employee

![Add Employee](screenshots/add_employee.png)

### 4. View All Employees

![View All Employees](screenshots/view_employees.png)

### 5. Search Employee

![Search Employee](screenshots/search_employee.png)

### 6. Update Employee Salary

![Update Employee Salary](screenshots/update_salary.png)

### 7. Remove Employee

![Remove Employee](screenshots/remove_employee.png)

### 8. Payroll Summary

![Payroll Summary](screenshots/payroll_summary.png)

------------------------------------------------------------------------

## 🧠 Python Concepts Demonstrated

  -----------------------------------------------------------------------
  Concept                             How It Is Used
  ----------------------------------- -----------------------------------
  Variables                           Store employee input and payroll
                                      calculations

  Lists and nested lists              Maintain employee records

  Functions                           Separate each employee-management
                                      operation into reusable functions

  `if`, `elif`, `else`                Handle menu selections and
                                      validation conditions

  `for` loops                         Search, display and process
                                      employee records

  `while` loop                        Keep the main menu running until
                                      the user exits

  `input()`                           Accept employee details and menu
                                      choices

  `print()`                           Display menus, employee records and
                                      status messages

  `append()`                          Add a new employee record

  `remove()`                          Delete an employee record

  `float()`                           Convert salary input into a numeric
                                      value

  `try` and `except`                  Handle invalid salary input

  `break`                             Stop a loop after a matching
                                      employee is found or the
                                      application exits

  `return`                            Stop an operation when a validation
                                      check fails

  `time.sleep()`                      Pause briefly after menu operations
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## ⚠️ Current Version: Notes and Limitations

This README describes the functionality present in the provided Python
source code.

-   **Temporary storage:** Employee records are stored in a Python list
    and are lost when the program closes.
-   **No database connection:** SQLite, MySQL or another database is not
    used.
-   **No graphical interface:** The current application runs in a
    terminal or command prompt. The dashboard image is a visual project
    cover, not an implemented GUI.
-   **Basic validation:** The program checks for duplicate Employee IDs
    and validates that salary values are numeric and greater than zero.
-   **Limited field validation:** The current version does not validate
    email format or prevent blank employee names, departments,
    designations or email addresses.
-   **Salary updates:** The salary update operation changes the
    employee's monthly salary in the in-memory list.
-   **Payroll calculations:** Payroll metrics are calculated from the
    employee records currently available in memory.
-   **Fixed pause:** The program waits five seconds after each menu
    operation using `time.sleep(5)`.

These are useful areas to improve in a future version.

------------------------------------------------------------------------

## 🚀 Future Enhancements

-   Store employee records permanently using SQLite or MySQL.
-   Build a graphical HR dashboard using Tkinter or a web interface
    using Streamlit.
-   Add employee login and administrator authentication.
-   Introduce role-based access for HR administrators and employees.
-   Add stronger validation for email addresses and required fields.
-   Add employee attendance and leave management.
-   Generate salary slips and payroll reports.
-   Add department-wise employee reports.
-   Export employee and payroll data to Excel or CSV.
-   Add employee performance tracking.
-   Add data visualizations for salary and department analysis.

------------------------------------------------------------------------

## 👩‍💻 Author

**Kshitij Shankar**

Aspiring Data Analyst \| Python \| SQL \| Excel

------------------------------------------------------------------------

## ⭐ Support

If you find this project useful for learning Python and understanding
basic HR management workflows, consider giving the repository a ⭐ on
GitHub.

------------------------------------------------------------------------

::: {align="center"}
**Built with Python 🐍 \| **
:::
