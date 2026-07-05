"""
Student Management System
--------------------------
Author: Adarsh Singh

A command-line app to add, update, delete, and list student records
(name, id, grade). Records are persisted to a JSON file so they are
saved between runs.

Demonstrates: OOP (classes, constructors, methods), file I/O, basic
validation (unique IDs), and formatted console output.
"""

import json
import os


# ---------------------------------------------------------------------
# Student class: represents a single student record
# ---------------------------------------------------------------------
class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        """Convert the Student object into a dictionary (for saving to JSON)."""
        return {
            "id": self.student_id,
            "name": self.name,
            "grade": self.grade,
        }

    @staticmethod
    def from_dict(data):
        """Create a Student object from a dictionary (when loading from JSON)."""
        return Student(data["id"], data["name"], data["grade"])

    def __str__(self):
        return f"ID: {self.student_id:<6} Name: {self.name:<20} Grade: {self.grade}"


# ---------------------------------------------------------------------
# StudentManager class: handles all operations on the collection
# of students, plus saving/loading from file
# ---------------------------------------------------------------------
class StudentManager:
    def __init__(self, filename="students.json"):
        self.filename = filename
        self.students = []
        self.load_from_file()

    # ----- File handling -----
    def load_from_file(self):
        """Load existing student records from the JSON file, if it exists."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as f:
                    data = json.load(f)
                    self.students = [Student.from_dict(item) for item in data]
            except (json.JSONDecodeError, KeyError):
                print("Warning: Could not read existing data file. Starting fresh.")
                self.students = []
        else:
            self.students = []

    def save_to_file(self):
        """Save the current list of students to the JSON file."""
        with open(self.filename, "w") as f:
            json.dump([s.to_dict() for s in self.students], f, indent=4)

    # ----- Core operations -----
    def add_student(self, student_id, name, grade):
        if self.find_student(student_id):
            print(f"Error: A student with ID '{student_id}' already exists.\n")
            return False

        new_student = Student(student_id, name, grade)
        self.students.append(new_student)
        self.save_to_file()
        print(f"Student '{name}' added successfully.\n")
        return True

    def update_student(self, student_id, name=None, grade=None):
        student = self.find_student(student_id)
        if not student:
            print(f"Error: No student found with ID '{student_id}'.\n")
            return False

        if name:
            student.name = name
        if grade:
            student.grade = grade

        self.save_to_file()
        print(f"Student '{student_id}' updated successfully.\n")
        return True

    def delete_student(self, student_id):
        student = self.find_student(student_id)
        if not student:
            print(f"Error: No student found with ID '{student_id}'.\n")
            return False

        self.students.remove(student)
        self.save_to_file()
        print(f"Student '{student_id}' deleted successfully.\n")
        return True

    def find_student(self, student_id):
        """Return the Student object with the given ID, or None if not found."""
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None

    def list_students(self):
        if not self.students:
            print("No student records found.\n")
            return

        print("\n----- Student Records -----")
        for student in self.students:
            print(student)
        print(f"----------------------------\nTotal students: {len(self.students)}\n")


# ---------------------------------------------------------------------
# CLI (command-line interface)
# ---------------------------------------------------------------------
def print_menu():
    print("=== Student Management System ===")
    print("1. Add Student")
    print("2. Update Student")
    print("3. Delete Student")
    print("4. List All Students")
    print("5. Exit")


def get_non_empty_input(prompt):
    """Keep asking until the user enters a non-empty value."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty. Please try again.")


def handle_add(manager):
    student_id = get_non_empty_input("Enter student ID: ")
    name = get_non_empty_input("Enter student name: ")
    grade = get_non_empty_input("Enter student grade: ")
    manager.add_student(student_id, name, grade)


def handle_update(manager):
    student_id = get_non_empty_input("Enter student ID to update: ")
    if not manager.find_student(student_id):
        print(f"Error: No student found with ID '{student_id}'.\n")
        return

    name = input("Enter new name (leave blank to keep unchanged): ").strip()
    grade = input("Enter new grade (leave blank to keep unchanged): ").strip()
    manager.update_student(student_id, name or None, grade or None)


def handle_delete(manager):
    student_id = get_non_empty_input("Enter student ID to delete: ")
    manager.delete_student(student_id)


def main():
    manager = StudentManager()

    while True:
        print_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            handle_add(manager)
        elif choice == "2":
            handle_update(manager)
        elif choice == "3":
            handle_delete(manager)
        elif choice == "4":
            manager.list_students()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose a number between 1 and 5.\n")


if __name__ == "__main__":
    main()