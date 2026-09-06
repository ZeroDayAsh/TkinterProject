🔐 Login & Hospital Management System
A Python Tkinter-based Login, Registration, and Hospital Management System with MySQL database integration.

This project provides a graphical authentication interface where users can register an account, sign in, recover forgotten passwords using security questions, and access a Hospital Management System after successful authentication.

🚧 Status: Experimental
This project is currently maintained on the experimental branch.

✨ Features
🔐 Login System
User login interface
Username/email and password authentication
Input validation
Login error messages
Password masking
Animated input fields
Admin login support
MySQL-based authentication
📝 Registration
New user registration
First name and last name
Contact/mobile number
Email address
Security question and answer
Password and password confirmation
Duplicate email checking
Terms and conditions confirmation
Form validation
🔑 Forgot Password
Forgot-password functionality
Email/user verification
Security-question verification
Security-answer verification
Password reset
Confirmation messages
🏥 Hospital Management System
After successful authentication, the application can open a Hospital Management System.

Features include:

Patient/hospital record management
Add records
Update records
Delete records
Display records in a table
Select records from the table
Prescription information display
Clear form fields
Logout
Exit confirmation
MySQL database storage
The hospital module uses a Tkinter Treeview to display database records and provides insert, update, fetch, and delete operations. 
G
GitHub
+1

🛠️ Technologies Used
Python 3
Tkinter — Graphical User Interface
MySQL — Database
MySQL Connector/Python — Python/MySQL connectivity
Pillow (PIL) — Image handling
Rich — Console output
ttk — Themed Tkinter widgets
The main login and registration modules import Tkinter, Pillow, Rich, and mysql.connector. 
G
GitHub
+1

📂 Project Structure
Login System/
│
├── login.py
├── register.py
├── hospital.py
├── dummy.py
├── requirements.txt
├── tempCodeRunnerFile.py
│
├── img/
│   └── login1.png
│
└── __pycache__/

The current GitHub folder contains these application files and the img directory. 
G
GitHub

🔄 Application Flow
              ┌─────────────────┐
              │    Start App    │
              └────────┬────────┘
                       │
                       ▼
              ┌─────────────────┐
              │   Login Window  │
              └────────┬────────┘
                       │
            ┌──────────┼──────────┐
            │          │          │
            ▼          ▼          ▼
       ┌────────┐ ┌──────────┐ ┌──────────────┐
       │ Sign In│ │ Sign Up  │ │Forgot Password│
       └───┬────┘ └────┬─────┘ └──────┬───────┘
           │           │              │
           ▼           ▼              ▼
       ┌────────┐ ┌──────────┐ ┌──────────────┐
       │ MySQL  │ │ Register │ │Security Check│
       │ Verify │ │  User    │ │ Password Reset│
       └───┬────┘ └──────────┘ └──────────────┘
           │
           ▼
   ┌─────────────────────┐
   │ Successful Login    │
   └──────────┬──────────┘
              │
              ▼
   ┌─────────────────────┐
   │ Hospital Management │
   │      System         │
   └─────────────────────┘

🚀 Installation
1. Clone the Repository
git clone https://github.com/ZeroDayAsh/TkinterProject.git

2. Switch to the Experimental Branch
cd TkinterProject
git checkout experimental

3. Open the Login System Folder
cd "Login System"

4. Create a Virtual Environment
Windows:

python -m venv venv
venv\Scripts\activate

Linux/macOS:

python3 -m venv venv
source venv/bin/activate

5. Install Dependencies
pip install -r requirements.txt

requirements.txt in the repository currently contains a large environment/package export. For a cleaner project setup, consider replacing it with only the packages actually required by this application.

🗄️ MySQL Database Setup
The application requires a local MySQL server.

Create a database named:

CREATE DATABASE my_data;

The application expects database tables for:

register
hospital

Register Table
The registration module stores information corresponding to:

First Name
Last Name
Contact
Email
Security Question
Security Answer
Password

The registration code checks whether an email already exists and then inserts the new account into the Register table. 
G
GitHub

Hospital Table
The Hospital Management System uses the Hospital table for patient/medical records.

The application performs:

INSERT
SELECT
UPDATE
DELETE

operations against the hospital records. 
G
GitHub

Important: The exact database schema should match the fields defined in hospital.py and register.py.

⚙️ Database Configuration
Before running the application, configure your MySQL connection.

The source currently uses a local MySQL database connection in several modules. 
G
GitHub
+2

For better security, it is recommended to replace hard-coded credentials with environment variables.

Example:

import os
import mysql.connector

conn = mysql.connector.connect(
    host=os.getenv("DB_HOST", "localhost"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME", "my_data")
)

Then configure:

DB_HOST=localhost
DB_USER=your_mysql_user
DB_PASSWORD=your_mysql_password
DB_NAME=my_data

⚠️ Security Warning
Never commit database passwords, API keys, or other secrets to GitHub.

If credentials have already been committed to a public repository, change/rotate them immediately and remove them from the source code.

▶️ Running the Application
From inside the Login System directory:

python login.py

The login window will open.

👤 Login
The application displays a login screen containing:

Username/email field
Password field
Sign In button
Sign Up button
Forgot Password button
The login code checks the supplied credentials against the database and displays an error for invalid credentials. 
G
GitHub

📝 Creating an Account
Click Sign Up from the login screen.

Complete the registration form with:

First Name
Last Name
Contact Number
Email
Security Question
Security Answer
Password
Confirm Password

The application validates required fields, password confirmation, password length, mobile number length, and terms acceptance before creating the account. 
G
GitHub

🔑 Resetting a Password
Click Forgot Password from the login window.

The application:

Checks the supplied email.
Displays the security-question interface.
Verifies the security answer.
Accepts a new password.
Updates the user's password in the database.
Displays a confirmation message.
This functionality is implemented in login.py. 
G
GitHub

🏥 Hospital Management
After successful authentication, the application can open the Hospital Management System.

The hospital interface provides a database-backed table and operations for managing records. 
G
GitHub

Available Operations
➕ Insert patient/medical record
✏️ Update record
🗑️ Delete record
🔄 Refresh/fetch records
📋 Select records
🧾 Generate/display prescription information
🧹 Clear fields
🚪 Logout
❌ Exit application
The database operations are implemented in hospital.py. 
G
GitHub

🖼️ Images
The application uses image resources from the img directory.

For example:

img/login1.png

Make sure the image directory is present when running the application. The login module loads the login image from the img folder. 
G
GitHub

🧪 Example Workflow
1. Start login.py
        ↓
2. Enter account credentials
        ↓
3. Click Sign In
        ↓
4. Credentials verified using MySQL
        ↓
5. Access Hospital Management System
        ↓
6. Add / Update / Delete hospital records

New users can instead:

Login
  ↓
Sign Up
  ↓
Enter Registration Details
  ↓
Validate Information
  ↓
Save Account to MySQL
  ↓
Return to Login

⚠️ Current Limitations
This project is currently experimental and has several areas that could be improved before production use:

Database credentials are currently stored directly in source code.
Passwords are stored/compared directly rather than using modern password hashing.
MySQL is required for the application.
Database tables must be created/configured manually.
The application is primarily designed as a desktop GUI.
Some dependencies in requirements.txt may not be necessary for the project.
Database configuration is not currently separated from application code.
🔒 Recommended Security Improvements
For production use, consider:

🔐 Hash passwords with a modern password-hashing algorithm such as Argon2 or bcrypt.
🔑 Move database credentials into environment variables.
🛡️ Use least-privilege MySQL accounts.
🔒 Validate and sanitize all user input.
🚫 Never commit secrets to GitHub.
🔄 Rotate any credentials that have previously been exposed.
🧩 Separate database configuration from the GUI code.
📋 Add proper exception handling for database connection failures.
📝 Add logging without storing sensitive information.
🔮 Future Improvements
Possible future enhancements:

👤 User roles and permissions
🔐 Secure password hashing
🛡️ Admin dashboard
📊 Hospital statistics and reports
🔎 Patient search
📅 Appointment management
💊 Medicine/inventory management
🧑‍⚕️ Doctor management
🏥 Department management
🧾 Billing system
📄 PDF prescription generation
🗃️ Automated database setup
🌐 Web-based version
🌙 Dark mode
📱 Modern responsive interface
🧪 Automated testing
🤝 Contributing
Contributions are welcome!

Fork the repository.
Create a feature branch:
git checkout -b feature/my-feature

Make your changes.
Commit your changes:
git add .
git commit -m "Add new feature"

Push your branch:
git push origin feature/my-feature

Open a Pull Request.
📄 License
No license is currently specified for this project.

If you plan to distribute or reuse the project, consider adding an appropriate open-source license such as the MIT License.

👨‍💻 Author
ZeroDayAsh

GitHub:

https://github.com/ZeroDayAsh/TkinterProject

⭐ Support
If you find this project useful, consider giving the repository a ⭐ on GitHub.

📌 Project Summary
Login & Hospital Management System is a Python desktop application combining a Tkinter authentication system with MySQL database functionality and a Hospital Management System.

It demonstrates:

GUI development with Tkinter
User registration
Login authentication
Password recovery
MySQL database integration
CRUD operations
Hospital record management
Prescription information display
Desktop application development
Built with Python 🐍 + Tkinter 🖥️ + MySQL 🗄️