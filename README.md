# 🎓 Student Performance Dashboard

A modular Python application for storing student records, calculating academic performance, and displaying class statistics through both a console interface and a Tkinter GUI.

## Features

- Add multiple student records
- Store name, roll number, age, gender, and marks for 5 subjects
- Calculate total marks and percentage
- Automatically assign grades
- Search students by roll number
- Find the highest scorer
- Calculate class average
- Calculate average marks for each subject
- Input validation and exception handling
- Console menu using `while`, `match-case`, `break`, and `continue`
- Recursive factorial function
- Tkinter graphical interface
- Save/load data using `data.json`

## Subjects

1. English
2. Math
3. Physics
4. Computer
5. Chemistry

## Grade System

| Percentage | Grade |
|---|---|
| 90-100 | A+ |
| 80-89 | A |
| 70-79 | B |
| 60-69 | C |
| 50-59 | D |
| Below 50 | F |

## File Structure

```text
student_dashboard/
├── main.py
├── gui.py
├── helpers.py
├── data.json
└── README.md
```

## Requirements

- Python 3.10 or newer
- Tkinter (usually included with standard Python on Windows)

## How to Run

Open PowerShell/Command Prompt inside the project folder.

### Console version

```bash
python main.py
```

### GUI version

```bash
python gui.py
```

## Python Concepts Demonstrated

- Variables and data types
- Input/output
- Arithmetic and comparison operators
- `if/elif/else`
- `for` loops
- `while` loops
- `match-case`
- `break` and `continue`
- Functions and scope
- Recursion
- Lists and nested list-like data
- String validation, slicing/length checks, and formatting
- `try/except`
- Tkinter GUI
- JSON file handling
- Modular programming

## How AI Was Used

AI was used as a coding assistant to help plan the project structure, explain Python concepts, generate reusable function ideas, and review the implementation against the assignment requirements. The code should still be tested and understood by the student before submission.

## Notes

The recursive factorial function is included specifically to demonstrate recursion. Very large roll numbers can produce extremely large factorial values, so normal student roll numbers are recommended.
