# 07 Student Management OOP

Console student management application written in Python with object-oriented design.

## Features

- Add a student with name, roll number, and grade.
- Show all saved students.
- Search a student by roll number.
- Update a student's grade.
- Validate empty names, invalid roll numbers, invalid grades, duplicate roll numbers, and corrupted saved records.
- Save students in `data/students.json`.

## OOP Structure

- `Person` is an abstract base class.
- `Student` inherits from `Person`, encapsulates name, roll number, and grade, and validates its own state.
- `StudentManager` manages a private list of `Student` objects and exposes methods for adding, listing, searching, and updating grades.

## Run

```powershell
python main.py
```

## Example

```text
=== Student Management System ===
1. Add new student
2. Show all students
3. Search student by roll number
4. Update grade
5. Exit
Choose: 1
Name: Ana
Roll number: 7
Grade (A-F): B
Student was added.

Choose: 2
--- Student List ---
Roll #7: Ana - grade: B

Choose: 3
Search roll number: 7
--- Search Result ---
Roll #7: Ana - grade: B

Choose: 4
Which student's grade should be updated? 7
New grade (A-F): A
Grade was updated.

Choose: 5
Goodbye!
```
