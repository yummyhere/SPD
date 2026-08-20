"""
gui.py
Tkinter GUI for the Student Performance Dashboard.
"""

import tkinter as tk
from tkinter import messagebox, ttk

from helpers import (
    SUBJECTS,
    assign_grade,
    calculate_percentage,
    format_name,
    search_student,
    show_stats,
    student_summary,
    validate_mark,
)
from main import load_students, save_students


class StudentDashboardGUI:
    """Main Tkinter application class."""

    def __init__(self, root):
        self.root = root
        self.root.title("Student Performance Dashboard")
        self.root.geometry("1050x700")
        self.root.minsize(900, 600)

        self.students = load_students()
        self.entries = {}

        self.build_ui()
        self.refresh_display()

    def build_ui(self):
        """Build all GUI widgets."""
        title = tk.Label(
            self.root,
            text="🎓 Student Performance Dashboard",
            font=("Segoe UI", 22, "bold"),
        )
        title.pack(pady=15)

        form = ttk.LabelFrame(self.root, text="Student Information", padding=15)
        form.pack(fill="x", padx=20, pady=5)

        fields = ["Name", "Roll No", "Age", "Gender"] + SUBJECTS

        for index, field in enumerate(fields):
            row = index // 4
            column = (index % 4) * 2

            ttk.Label(form, text=field).grid(
                row=row, column=column, padx=8, pady=7, sticky="w"
            )

            entry = ttk.Entry(form, width=20)
            entry.grid(row=row, column=column + 1, padx=8, pady=7)
            self.entries[field] = entry

        buttons = ttk.Frame(self.root)
        buttons.pack(pady=12)

        ttk.Button(buttons, text="Add Student", command=self.add_student).grid(
            row=0, column=0, padx=6
        )
        ttk.Button(buttons, text="Clear Form", command=self.clear_form).grid(
            row=0, column=1, padx=6
        )
        ttk.Button(buttons, text="Show Statistics", command=self.show_statistics).grid(
            row=0, column=2, padx=6
        )
        ttk.Button(buttons, text="Save Data", command=self.save_data).grid(
            row=0, column=3, padx=6
        )

        search_frame = ttk.Frame(self.root)
        search_frame.pack(pady=5)

        ttk.Label(search_frame, text="Search Roll No:").pack(side="left", padx=5)

        self.search_entry = ttk.Entry(search_frame, width=20)
        self.search_entry.pack(side="left", padx=5)

        ttk.Button(
            search_frame, text="Search", command=self.search
        ).pack(side="left", padx=5)

        ttk.Button(
            search_frame, text="Show All", command=self.refresh_display
        ).pack(side="left", padx=5)

        display_frame = ttk.LabelFrame(
            self.root, text="Student Performance", padding=10
        )
        display_frame.pack(fill="both", expand=True, padx=20, pady=10)

        self.output = tk.Text(
            display_frame,
            wrap="word",
            font=("Consolas", 10),
        )
        self.output.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(
            display_frame, orient="vertical", command=self.output.yview
        )
        scrollbar.pack(side="right", fill="y")
        self.output.config(yscrollcommand=scrollbar.set)

    def add_student(self):
        """Validate form data and add a student."""
        try:
            name = format_name(self.entries["Name"].get())
            roll_no = int(self.entries["Roll No"].get())
            age = int(self.entries["Age"].get())
            gender = self.entries["Gender"].get().strip()

            if not gender:
                raise ValueError("Gender cannot be empty.")
            if age < 1 or age > 120:
                raise ValueError("Age must be between 1 and 120.")
            if search_student(self.students, roll_no):
                raise ValueError("That roll number already exists.")

            marks = []
            for subject in SUBJECTS:
                marks.append(validate_mark(self.entries[subject].get()))

            total, percentage = calculate_percentage(marks)

            student = {
                "name": name,
                "roll_no": roll_no,
                "age": age,
                "gender": gender,
                "marks": marks,
                "total": total,
                "percentage": percentage,
                "grade": assign_grade(percentage),
            }

            self.students.append(student)
            self.refresh_display()
            self.clear_form()
            messagebox.showinfo("Success", "Student added successfully!")

        except (ValueError, TypeError, ZeroDivisionError) as error:
            messagebox.showerror("Invalid Input", str(error))

    def refresh_display(self):
        """Show all students in the text area."""
        self.output.delete("1.0", tk.END)

        if not self.students:
            self.output.insert(tk.END, "No students added yet.")
            return

        for student in self.students:
            self.output.insert(tk.END, student_summary(student))
            self.output.insert(tk.END, "\n" + "-" * 65 + "\n")

    def clear_form(self):
        """Reset all form fields."""
        for entry in self.entries.values():
            entry.delete(0, tk.END)

    def search(self):
        """Search for a student using roll number."""
        try:
            roll_no = int(self.search_entry.get())
            student = search_student(self.students, roll_no)

            self.output.delete("1.0", tk.END)

            if student:
                self.output.insert(tk.END, student_summary(student))
            else:
                self.output.insert(tk.END, "Student not found.")

        except ValueError:
            messagebox.showerror("Invalid Input", "Enter a valid roll number.")

    def show_statistics(self):
        """Display class statistics."""
        stats = show_stats(self.students)

        if not stats["highest"]:
            messagebox.showinfo("Statistics", "No students available.")
            return

        subject_text = "\n".join(
            f"{subject}: {average:.2f}"
            for subject, average in zip(SUBJECTS, stats["subject_averages"])
        )

        messagebox.showinfo(
            "Class Statistics",
            f"Highest Scorer: {stats['highest']['name']}\n"
            f"Highest Percentage: {stats['highest']['percentage']:.2f}%\n\n"
            f"Class Average: {stats['class_average']:.2f}%\n\n"
            f"Subject Averages:\n{subject_text}",
        )

    def save_data(self):
        """Save current records to JSON."""
        save_students(self.students)
        messagebox.showinfo("Saved", "Student data saved successfully.")


if __name__ == "__main__":
    root = tk.Tk()
    app = StudentDashboardGUI(root)
    root.mainloop()
