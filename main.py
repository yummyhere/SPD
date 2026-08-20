"""
main.py
Console-based Student Performance Dashboard.
"""

import json
from pathlib import Path

from helpers import (
    SUBJECTS,
    assign_grade,
    calculate_percentage,
    factorial,
    format_name,
    search_student,
    show_stats,
    student_summary,
    validate_mark,
)

DATA_FILE = Path(__file__).parent / "data.json"


def get_non_empty(prompt):
    """Keep asking until the user enters a non-empty value."""
    while True:
        value = input(prompt).strip()
        if not value:
            print("This field cannot be empty. Try again.")
            continue
        return value


def get_integer(prompt, minimum=None, maximum=None):
    """Safely read an integer with validation."""
    while True:
        try:
            value = int(input(prompt))
            if minimum is not None and value < minimum:
                raise ValueError
            if maximum is not None and value > maximum:
                raise ValueError
            return value
        except ValueError:
            print("Please enter a valid number within the allowed range.")


def get_student_from_input(students):
    """Collect and validate one student's complete record."""
    while True:
        try:
            name = format_name(get_non_empty("Name: "))

            roll_no = get_integer("Roll No: ", 1)
            if search_student(students, roll_no):
                print("That roll number already exists.")
                continue

            age = get_integer("Age: ", 1, 120)
            gender = get_non_empty("Gender: ")

            marks = []
            for subject in SUBJECTS:
                while True:
                    try:
                        marks.append(validate_mark(input(f"{subject} marks (0-100): ")))
                        break
                    except ValueError as error:
                        print(f"Invalid marks: {error}")
                        continue

            total, percentage = calculate_percentage(marks)
            grade = assign_grade(percentage)

            return {
                "name": name,
                "roll_no": roll_no,
                "age": age,
                "gender": gender,
                "marks": marks,
                "total": total,
                "percentage": percentage,
                "grade": grade,
                "roll_factorial": factorial(roll_no),
            }

        except (ValueError, TypeError, ZeroDivisionError) as error:
            print(f"Input error: {error}")
            print("Please enter the student information again.")


def save_students(students):
    """Save student records to JSON."""
    try:
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)
        print("Data saved successfully.")
    except OSError as error:
        print(f"Could not save data: {error}")


def load_students():
    """Load student records from JSON if it exists."""
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError):
        print("Could not read saved data. Starting with an empty list.")
        return []


def display_all(students):
    """Display every stored student."""
    if not students:
        print("\nNo students have been added yet.")
        return

    print("\n========== STUDENT PERFORMANCE ==========")
    for student in students:
        print(student_summary(student))
        print("-" * 42)


def display_stats(students):
    """Display highest scorer, class average, and subject averages."""
    stats = show_stats(students)

    if not stats["highest"]:
        print("\nNo statistics available yet.")
        return

    print("\n========== CLASS STATISTICS ==========")
    highest = stats["highest"]
    print(f"Highest Scorer: {highest['name']} ({highest['percentage']:.2f}%)")
    print(f"Class Average: {stats['class_average']:.2f}%")

    print("\nSubject Averages:")
    for subject, average in zip(SUBJECTS, stats["subject_averages"]):
        print(f"- {subject}: {average:.2f}")


def menu():
    """Run the console menu until the user exits."""
    students = load_students()

    print("=" * 50)
    print("WELCOME TO THE STUDENT PERFORMANCE DASHBOARD")
    print("=" * 50)

    while True:
        print(
            "\n1. Add Student\n"
            "2. Display All Students\n"
            "3. Search Student\n"
            "4. Show Statistics\n"
            "5. Save Data\n"
            "6. Exit"
        )

        choice = input("Choose an option: ").strip()

        match choice:
            case "1":
                students.append(get_student_from_input(students))
                print("Student added successfully.")

            case "2":
                display_all(students)

            case "3":
                roll_no = get_integer("Enter Roll No to search: ", 1)
                student = search_student(students, roll_no)
                if student:
                    print("\n" + student_summary(student))
                else:
                    print("Student not found.")

            case "4":
                display_stats(students)

            case "5":
                save_students(students)

            case "6":
                save_students(students)
                print("Goodbye! 👋")
                break

            case _:
                print("Invalid menu choice. Please choose 1-6.")
                continue


if __name__ == "__main__":
    menu()
