# Student Record Management System

A simple command-line based **Student Record Management System** built using **Python**. This project demonstrates the fundamentals of Python programming, including dictionaries, functions, loops, conditionals, file handling, and JSON data persistence.

Student records are stored permanently in a `students.json` file, allowing data to persist even after the program is closed.

---

## Features

- Add new student records
- View all student records
- Search for a student by Student ID
- Update existing student information
- Delete student records
- Automatic data saving using JSON
- Automatic data loading when the program starts
- Duplicate Student ID detection

---

## Technologies Used

- Python 3
- JSON
- File Handling

---

## Project Structure

```
student-record-management-system/
│
├── main.py            # Main application
├── students.json      # Stores student records
└── README.md
```

---

## Student Record Format

Each student record contains:

- Student ID
- Name
- Age
- Stream
- Branch
- Year
- Semester

Example:

```json
{
    "101": {
        "Name": "Alice",
        "Age": 20,
        "Stream": "Engineering",
        "Branch": "Computer Science",
        "Year": 2,
        "Sem": 4
    }
}
```

---


## How to Run

1. Clone the repository

```bash
git clone https://github.com/arijeetcodes/Student-Record-Management-System.git
```

2. Navigate to the project directory

```bash
cd student-record-management-system
```

3. Run the program

```bash
python main.py
```

If `students.json` does not exist, the program will automatically create it when the first record is saved.

---

## Concepts Practiced

This project helped me practice:

- Variables
- Data Types
- Dictionaries
- Nested Dictionaries
- Functions
- Loops
- Conditional Statements
- CRUD Operations
- File Handling
- JSON Serialization
- Modular Programming

---

## CRUD Operations

Operation:
- Create (Add Student)
- Read (Search Student)
- Update (Update Record)
- Delete (Delete Record)

---

## Future Improvements

Planned features:

- Add student marks
- Calculate percentage
- Grade calculation
- Pass/Fail status
- Find topper
- Class statistics
- Export data to CSV
- Exception handling for invalid input
- Object-Oriented Programming (OOP) version
- SQLite database integration
- GUI using Tkinter
- Flask web application

---

## Sample Output

```
============================================
         Student Record Management
============================================

1. Add Student
2. View Student
3. Search Student
4. Update Record
5. Delete Record
6. Exit

Enter Your Choice:
```

---

## Author

Developed by **arijeetcodes** as a Python learning project to strengthen programming fundamentals and build practical CRUD applications.
