"""
helpers.py
Reusable functions for the Student Performance Dashboard.
"""

SUBJECTS = ["English", "Math", "Physics", "Computer", "Chemistry"]


def calculate_percentage(marks):
    """Return total marks and percentage for five subjects."""
    try:
        total = sum(marks)
        percentage = (total / (len(marks) * 100)) * 100
        return total, percentage
    except ZeroDivisionError:
        return 0, 0


def assign_grade(percentage):
    """Assign a grade using if/elif/else."""
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


def factorial(number):
    """Recursive factorial function, included to demonstrate recursion."""
    if number <= 1:
        return 1
    return number * factorial(number - 1)


def format_name(name):
    """Validate and format a student's name."""
    name = name.strip()

    if not name:
        raise ValueError("Name cannot be empty.")
    if len(name) < 2:
        raise ValueError("Name must contain at least 2 characters.")
    if any(char.isdigit() for char in name):
        raise ValueError("Name must not contain numbers.")

    return " ".join(word.capitalize() for word in name.split())


def validate_mark(mark):
    """Validate a mark from 0 to 100."""
    mark = float(mark)
    if not 0 <= mark <= 100:
        raise ValueError("Marks must be between 0 and 100.")
    return mark


def search_student(students, roll_no):
    """Search for a student by roll number."""
    for student in students:
        if student["roll_no"] == roll_no:
            return student
    return None


def show_stats(students):
    """Calculate and return overall class statistics."""
    if not students:
        return {
            "highest": None,
            "class_average": 0,
            "subject_averages": [0] * len(SUBJECTS),
        }

    highest = max(students, key=lambda student: student["percentage"])

    subject_averages = []
    for index in range(len(SUBJECTS)):
        average = sum(student["marks"][index] for student in students) / len(students)
        subject_averages.append(average)

    class_average = sum(student["percentage"] for student in students) / len(students)

    return {
        "highest": highest,
        "class_average": class_average,
        "subject_averages": subject_averages,
    }


def student_summary(student):
    """Return a formatted summary of one student."""
    marks_text = ", ".join(
        f"{subject}: {mark:g}"
        for subject, mark in zip(SUBJECTS, student["marks"])
    )

    return (
        f"Name: {student['name']}\n"
        f"Roll No: {student['roll_no']}\n"
        f"Age: {student['age']}\n"
        f"Gender: {student['gender']}\n"
        f"Marks: {marks_text}\n"
        f"Total: {student['total']}/500\n"
        f"Percentage: {student['percentage']:.2f}%\n"
        f"Grade: {student['grade']}\n"
    )
