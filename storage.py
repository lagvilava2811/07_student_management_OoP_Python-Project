"""JSON storage helpers for students."""

import json
from pathlib import Path

from models import Student


DATA_DIR = Path(__file__).parent / "data"
STUDENTS_FILE = DATA_DIR / "students.json"


def ensure_storage():
    DATA_DIR.mkdir(exist_ok=True)
    if not STUDENTS_FILE.exists():
        STUDENTS_FILE.write_text("[]", encoding="utf-8")


def load_students():
    try:
        raw_students = json.loads(STUDENTS_FILE.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as error:
        print(f"Warning: students.json is not valid JSON. Starting with an empty list. ({error})")
        return []

    if not isinstance(raw_students, list):
        print("Warning: students.json must contain a list. Starting with an empty list.")
        return []

    students = []
    skipped_count = 0
    seen_roll_numbers = set()

    for item in raw_students:
        try:
            student = Student.from_dict(item)
            if student.roll_number in seen_roll_numbers:
                skipped_count += 1
                continue
            students.append(student)
            seen_roll_numbers.add(student.roll_number)
        except (KeyError, ValueError, TypeError):
            skipped_count += 1

    if skipped_count:
        print(f"Warning: skipped {skipped_count} invalid saved student record(s).")

    return students


def save_students(students):
    ensure_storage()
    data = [student.to_dict() for student in students]
    STUDENTS_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
