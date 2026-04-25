# 🐍 Tkinter Project

A simple Python GUI application built with **Tkinter** for managing student details with MySQL database integration.

## 📋 Features

- **Insert Data** ➕ - Add new student records (Serial No, Name, Course, Age)
- **Fetch Records** 🔍 - Search and retrieve student information by Serial No
- **Form Validation** ✅ - Ensures all fields are filled before submission
- **Database Integration** 🗄️ - Connected to MySQL for data persistence
- **Error Handling** ⚠️ - Displays appropriate error messages for database operations

## 🛠️ Technology Stack

- **Language**: Python 🐍
- **GUI Framework**: Tkinter
- **Database**: MySQL
- **Database Driver**: mysql-connector-python

## 📝 Application Details

The application provides a form interface with the following fields:

- **Serial No** - Unique identifier for each student
- **Name** - Student's name
- **Course** - Course enrolled
- **Age** - Age group (Radio buttons: 18- or 18+)

### Buttons

- **Insert** - Saves student details to the database
- **Fetch Record** - Retrieves existing records by Serial No

## ⚙️ Requirements

- Python 3.x
- Tkinter (usually included with Python)
- MySQL Server
- mysql-connector-python

## 🚀 Usage

1. Ensure MySQL server is running with database `dhaniya` and table `tkinter_project`
2. Run the application:
   ```bash
   python PyProject.py
   ```
3. Fill in the form fields and click **Insert** to add records
4. Enter a Serial No and click **Fetch Record** to retrieve data

## 📂 Project Structure

```
Tkinter-project/
├── PyProject.py      # Main application file
├── Output.png        # Application screenshot
└── README.md         # This file
```
