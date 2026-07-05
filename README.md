# Student Management System

A command-line Student Management System built in Python using Object-Oriented Programming.

**Author:** Adarsh Singh

##  Project Overview
A CLI application to **add**, **update**, **delete**, and **list** student records (name, ID, grade). Records are persisted to a JSON file so data is saved between runs.

##  Features
- Add a new student (with unique ID validation)
- Update an existing student's name and/or grade
- Delete a student by ID
- List all student records in a clean, formatted table
- Data is automatically saved to `students.json` and reloaded the next time you run the program

##  Concepts Demonstrated
- **OOP basics:** `Student` class (data model) and `StudentManager` class (business logic), constructors, and methods
- **File I/O:** reading/writing JSON to persist data
- **Validation:** prevents duplicate student IDs and empty input fields
- **Formatted console output**

##  Project Structure
```
student_management_system/
│── student_management_system.py   # Main application
│── students.json                  # Auto-created data file (after first run)
└── README.md
```

##  How to Run
1. Make sure you have Python 3 installed.
2. Clone or download this repository.
3. Open a terminal in the project folder and run:
   ```
   python student_management_system.py
   ```
4. Use the on-screen menu to add, update, delete, or list students.

##  Example Usage
```
=== Student Management System ===
1. Add Student
2. Update Student
3. Delete Student
4. List All Students
5. Exit
Choose an option (1-5): 1
Enter student ID: 101
Enter student name: Adarsh Singh
Enter student grade: A
Student 'Adarsh Singh' added successfully.
```

##  Data Storage
Student records are stored in `students.json` in this format:
```json
[
    {
        "id": "101",
        "name": "Adarsh Singh",
        "grade": "A"
    }
]
```

---
*Created by Adarsh Singh*