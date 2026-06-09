from models import Student, StudentManager
from storage import ensure_storage, load_students, save_students


def read_required_text(label):
    while True:
        value = input(f"{label}: ").strip()
        if value:
            return value
        print(f"Error: {label.lower()} cannot be empty.")


def read_roll_number(prompt="Roll number: "):
    while True:
        try:
            number = int(input(prompt).strip())
            return Student.validate_roll_number(number)
        except ValueError as error:
            print(f"Error: {error}")


def read_grade(prompt="Grade (A-F): "):
    while True:
        try:
            return Student.validate_grade(input(prompt))
        except ValueError as error:
            print(f"Error: {error}")


def add_student(manager):
    try:
        name = read_required_text("Name")
        roll_number = read_roll_number()
        grade = read_grade()
        manager.add_student(Student(name, roll_number, grade))
        save_students(manager.get_all_students())
        print("Student was added.")
    except (TypeError, ValueError) as error:
        print(f"Error: {error}")


def show_students(manager):
    students = manager.get_all_students()
    print("\n--- Student List ---")
    if not students:
        print("No students yet.")
        return

    for student in students:
        print(student)


def search_student(manager):
    roll_number = read_roll_number("Search roll number: ")
    student = manager.find_by_roll_number(roll_number)

    print("\n--- Search Result ---")
    if student:
        print(student)
    else:
        print("Student was not found.")


def update_student_grade(manager):
    roll_number = read_roll_number("Which student's grade should be updated? ")
    student = manager.find_by_roll_number(roll_number)
    if not student:
        print("Student was not found.")
        return

    new_grade = read_grade("New grade (A-F): ")
    if manager.update_grade(roll_number, new_grade):
        save_students(manager.get_all_students())
        print("Grade was updated.")


def main():
    ensure_storage()
    manager = StudentManager(load_students())

    while True:
        print("\n=== Student Management System ===")
        print("1. Add new student")
        print("2. Show all students")
        print("3. Search student by roll number")
        print("4. Update grade")
        print("5. Exit")

        choice = input("Choose: ").strip()
        if choice == "1":
            add_student(manager)
        elif choice == "2":
            show_students(manager)
        elif choice == "3":
            search_student(manager)
        elif choice == "4":
            update_student_grade(manager)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Error: choose 1-5.")


if __name__ == "__main__":
    main()
