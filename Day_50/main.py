
import logging

import database
from student import Student

from pathlib import Path

logging.basicConfig(
    filename=Path(__file__).resolve().with_name(
        "student_management.log"
    ),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def add_student():
    try:
        name = input("Enter student name: ")
        course = input("Enter course: ")
        marks = float(input("Enter marks: "))

        student = Student(name, course, marks)
        student_id = database.add_student(student)

        print(f"\nStudent added successfully! ID: {student_id}")
        logging.info("Student added: ID %s", student_id)

    except ValueError as error:
        print("Invalid input:", error)


def view_students():
    students = database.get_all_students()

    if not students:
        print("\nNo student records found.")
        return

    print("\n========== STUDENT RECORDS ==========")

    for student in students:
        print(
            f"ID: {student['id']} | "
            f"Name: {student['name']} | "
            f"Course: {student['course']} | "
            f"Marks: {student['marks']}"
        )


def search_student():
    try:
        student_id = int(input("Enter student ID: "))

        student = database.search_student(student_id)

        if student:
            print("\nStudent Found:")
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Course:", student["course"])
            print("Marks:", student["marks"])
        else:
            print("Student not found.")

    except ValueError:
        print("Please enter a valid numeric ID.")


def update_student():
    try:
        student_id = int(input("Enter student ID to update: "))

        if not database.search_student(student_id):
            print("Student not found.")
            return

        name = input("Enter new name: ")
        course = input("Enter new course: ")
        marks = float(input("Enter new marks: "))

        student = Student(name, course, marks)

        if database.update_student(student_id, student):
            print("Student updated successfully!")
            logging.info("Student updated: ID %s", student_id)

    except ValueError as error:
        print("Invalid input:", error)


def delete_student():
    try:
        student_id = int(input("Enter student ID to delete: "))

        if database.delete_student(student_id):
            print("Student deleted successfully!")
            logging.info("Student deleted: ID %s", student_id)
        else:
            print("Student not found.")

    except ValueError:
        print("Please enter a valid numeric ID.")


def show_average():
    average = database.calculate_average()
    print(f"\nAverage Marks: {average:.2f}")


def main():
    database.initialize_database()

    while True:
        print("\n========== STUDENT MANAGEMENT SYSTEM ==========")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Calculate Average Marks")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            show_average()

        elif choice == "7":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice. Please select 1 to 7.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nApplication closed.")
