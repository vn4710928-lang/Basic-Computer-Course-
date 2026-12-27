# 16 — Python Programming Foundations

Python is a general-purpose programming language. Install it from the official Python website or a trusted package manager. Check the version with python --version or python3 --version.

## First program
~~~python
print("Hello, computer course!")
~~~

Save as hello.py and run with python hello.py; executable names vary by platform.

## Core concepts
- Variables refer to values; use meaningful names.
- Common types: int, float, str, bool, list, tuple, dict and set.
- Operators perform arithmetic, comparison and logical operations.
- if/elif/else selects a path.
- for and while repeat work.
- Functions package reusable logic.
- Modules organize code.
- Exceptions represent errors that can be handled.
- Files allow programs to read and write persistent data.

~~~python
name = input("Your name: ").strip()
if name:
    print(f"Welcome, {name}!")
else:
    print("Name was not entered.")
~~~

## Collections and functions
~~~python
marks = [72, 81, 64]
print(sum(marks) / len(marks))

def percentage(obtained, maximum):
    if maximum <= 0:
        raise ValueError("maximum must be positive")
    return obtained * 100 / maximum

print(round(percentage(420, 500), 2))
~~~

## Files
~~~python
from pathlib import Path

path = Path("practice.txt")
path.write_text("Computer course\n", encoding="utf-8")
print(path.read_text(encoding="utf-8"))
~~~

Handle missing files, permissions, invalid data and encoding errors explicitly. Do not overwrite important files in exercises.

## Good practice
Use four-space indentation, descriptive names, small functions, tests and version control. Avoid hard-coded secrets. Use virtual environments for third-party packages and install only trusted dependencies.

## Exercises
1. Convert Celsius to Fahrenheit.
2. Find the largest of three numbers.
3. Calculate the average of a list of marks.
4. Count words in a text file.
5. Create a menu-driven calculator and handle invalid input.

Reference: [Official Python Tutorial](https://docs.python.org/3/tutorial/).
