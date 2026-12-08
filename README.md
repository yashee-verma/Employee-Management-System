# Employee Management System

A database-driven desktop application developed using Python, Tkinter, and MySQL to efficiently manage employee records through a user-friendly graphical interface.

The application supports employee registration, removal, promotion, searching, and displaying employee records with permanent database storage.

## Features

### Core Functionalities

- **Add Employee:** Register new employees with their name, email, department, designation, and annual salary.
- **Remove Employee:** Delete existing employee records with a confirmation dialog.
- **Promote Employee:** Update an employee's designation and increase their salary.
- **Display Employees:** Retrieve and display all employee records from the MySQL database.

### Additional Functionalities

- Search and filter employee records.
- Automatic employee ID generation.
- Employee record counter.
- Input validation for employee details.
- Duplicate email prevention.
- Email format validation.
- Negative salary prevention.
- Invalid salary amount detection.
- Automatic table creation.
- Database exception handling.
- Persistent data storage.
- Secure database credential management using environment variables.
- Parameterized SQL queries to prevent SQL injection.
- Automated unit testing.

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python 3.11 | Application logic |
| Tkinter | Graphical user interface |
| Tkinter ttk | Styled widgets and employee table |
| MySQL | Relational database management |
| MySQL Connector | Python-MySQL connectivity |
| Python-dotenv | Environment variable management |
| Unittest | Automated unit testing |
| Git and GitHub | Version control |

## Application Architecture

The application follows a modular architecture that separates the graphical user interface, business logic, and database operations.

```text
Tkinter User Interface
         |
         v
Employee Service Layer
         |
         v
Database Access Layer
         |
         v
     MySQL Database
```

This architecture improves code readability, maintainability, and separation of concerns.

## Project Structure

```text
Employee-Management-System/
|
|-- app.py
|-- database.py
|-- employee_service.py
|-- schema.sql
|-- requirements.txt
|-- .env.example
|-- .gitignore
|-- README.md
|
|-- tests/
|   |-- test_service.py
|
|-- screenshots/
    |-- dashboard.png
    |-- duplication_validation.png
    |-- inputvalidation.png
    |-- mysqlintegration.png
    |-- namepromotion.png
    |-- negativesalary.png
    |-- promoted.png
    |-- salarypromotion.png
    |-- validamount.png
    |-- validemail.png
```

## Application Screenshots

### 1. Employee Dashboard

The main application interface provides employee registration, searching, displaying, promotion, and removal functionalities.

![Employee Dashboard](screenshots/dashboard.png)

### 2. Employee Promotion

The promotion functionality allows users to update an employee's designation and increase their annual salary.

#### Enter New Designation

![Designation Promotion](screenshots/namepromotion.png)

#### Enter Salary Increment

![Salary Promotion](screenshots/salarypromotion.png)

#### Employee Successfully Promoted

![Promotion Result](screenshots/promoted.png)

### 3. Input Validation

The application validates employee details before performing database operations to maintain data accuracy and consistency.

#### Empty Form Validation

![Input Validation](screenshots/inputvalidation.png)

#### Email Validation

![Email Validation](screenshots/validemail.png)

#### Duplicate Email Prevention

![Duplicate Email Validation](screenshots/duplication_validation.png)

#### Negative Salary Validation

![Negative Salary Validation](screenshots/negativesalary.png)

#### Invalid Salary Amount Validation

![Salary Amount Validation](screenshots/validamount.png)

### 4. MySQL Database Integration

Employee records are permanently stored in a MySQL database. Records remain available even after closing and restarting the application.

![MySQL Database Integration](screenshots/mysqlintegration.png)

## Database Schema

Database name: `employee_management`

Table name: `employees`

| Column | Data Type | Description |
|--------|-----------|-------------|
| id | INT | Primary key and auto-increment |
| name | VARCHAR(100) | Employee name |
| email | VARCHAR(150) | Unique employee email |
| department | VARCHAR(100) | Employee department |
| designation | VARCHAR(100) | Employee designation |
| salary | DECIMAL(12,2) | Annual employee salary |
| created_at | TIMESTAMP | Record creation timestamp |

The DECIMAL data type is used for salary values to maintain monetary precision.

## Installation and Setup

### Prerequisites

- Python 3.10 or above
- MySQL Server
- MySQL Workbench (optional)
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Employee-Management-System.git
cd Employee-Management-System
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Alternatively, on Windows:

```bash
py -m venv .venv
```

### Step 3: Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### Step 4: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Create the MySQL Database

Open MySQL Workbench or the MySQL command-line client and execute:

```sql
CREATE DATABASE IF NOT EXISTS employee_management
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

The application automatically creates the required employee table during initialization.

### Step 6: Configure Environment Variables

Create a `.env` file using the provided `.env.example` template.

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Linux or macOS:

```bash
cp .env.example .env
```

Update the database credentials in the `.env` file:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=employee_management
```

Replace the placeholder password with your MySQL password.

Never commit the `.env` file containing actual database credentials.

### Step 7: Run the Application

```bash
python app.py
```

The Employee Management System window will open after a successful database connection.

## How the Application Works

### Add Employee

The application collects employee details from the registration form, validates the input, and inserts a new employee record into the MySQL database.

### Remove Employee

The user selects an employee from the employee directory. After confirmation, the corresponding record is deleted using the employee's unique ID.

### Promote Employee

The user selects an employee and provides a new designation and salary increment. The application updates the corresponding employee record in MySQL.

### Display Employees

Employee records are retrieved from the database using SQL SELECT queries and displayed using the Tkinter Treeview widget.

### Database Persistence

Database changes are committed to MySQL. When the application is restarted, existing records are retrieved from the database and displayed automatically.

## Security and Reliability

- Parameterized SQL queries to prevent SQL injection.
- Environment variables for database credentials.
- Unique email constraints to prevent duplicate records.
- Input validation before database operations.
- Confirmation dialog before employee deletion.
- Transaction management using commit and rollback.
- Database connection cleanup and exception handling.

## Testing

The application has been tested through manual functionality testing and automated unit testing.

### Run Automated Tests

```bash
python -m unittest discover -s tests -v
```

### Automated Test Results

| Test Case | Status |
|-----------|--------|
| Employee Addition | Passed |
| Employee Display | Passed |
| Invalid Email Validation | Passed |
| Invalid Salary Validation | Passed |
| Nonexistent Employee Removal | Passed |
| Employee Promotion | Passed |

```text
Ran 6 tests in 0.003s

OK
```

All six automated unit tests passed successfully.

### Manual Testing

| Functionality | Status |
|---------------|--------|
| Add Employee | Passed |
| Remove Employee | Passed |
| Promote Employee | Passed |
| Display Employees | Passed |
| Search Employees | Passed |
| Empty Form Validation | Passed |
| Duplicate Email Validation | Passed |
| Invalid Email Validation | Passed |
| Negative Salary Validation | Passed |
| Invalid Salary Amount Validation | Passed |
| Database Persistence | Passed |
| MySQL Integration | Passed |

## Future Enhancements

- Employee profile editing.
- Role-based authentication.
- Employee promotion history.
- Export employee records to CSV or Excel.
- Department-wise employee analytics.
- Attendance and leave management.
- Advanced filtering and sorting.

## Conclusion

The Employee Management System provides a reliable and user-friendly solution for managing employee information. It demonstrates Python programming, graphical user interface development, relational database integration, input validation, modular architecture, and automated software testing.