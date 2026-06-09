"""Domain classes for the console student management system."""

from abc import ABC, abstractmethod


class Person(ABC):
    """Base class for people displayed by the system."""

    def __init__(self, name):
        self.name = name

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise ValueError("Name must be text.")

        value = value.strip()
        if not value:
            raise ValueError("Name cannot be empty.")

        self.__name = value

    @abstractmethod
    def display_info(self):
        """Return a human-readable description."""


class Student(Person):
    """Represents one validated student with encapsulated attributes."""

    VALID_GRADES = {"A", "B", "C", "D", "E", "F"}

    def __init__(self, name, roll_number, grade):
        super().__init__(name)
        self.roll_number = roll_number
        self.grade = grade

    @property
    def roll_number(self):
        return self.__roll_number

    @roll_number.setter
    def roll_number(self, value):
        self.__roll_number = self.validate_roll_number(value)

    @property
    def grade(self):
        return self.__grade

    @grade.setter
    def grade(self, value):
        self.__grade = self.validate_grade(value)

    @classmethod
    def validate_roll_number(cls, value):
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError("Roll number must be a positive integer.")
        if value <= 0:
            raise ValueError("Roll number must be a positive integer.")
        return value

    @classmethod
    def validate_grade(cls, value):
        if not isinstance(value, str):
            raise ValueError("Grade must be text.")

        value = value.strip().upper()
        if len(value) != 1 or value not in cls.VALID_GRADES:
            raise ValueError("Grade must be A, B, C, D, E, or F.")

        return value

    def to_dict(self):
        return {"name": self.name, "roll_number": self.roll_number, "grade": self.grade}

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], int(data["roll_number"]), data["grade"])

    def display_info(self):
        return f"Roll #{self.roll_number}: {self.name} - grade: {self.grade}"

    def __str__(self):
        return self.display_info()


class StudentManager:
    """Manages a private list of Student objects."""

    def __init__(self, students=None):
        self.__students = []
        for student in students or []:
            self.add_student(student)

    def add_student(self, student):
        if not isinstance(student, Student):
            raise TypeError("Only Student objects can be added.")
        if self.find_by_roll_number(student.roll_number):
            raise ValueError("A student with this roll number already exists.")
        self.__students.append(student)

    def get_all_students(self):
        return self.__students.copy()

    def find_by_roll_number(self, roll_number):
        roll_number = Student.validate_roll_number(roll_number)
        for student in self.__students:
            if student.roll_number == roll_number:
                return student
        return None

    def update_grade(self, roll_number, new_grade):
        student = self.find_by_roll_number(roll_number)
        if not student:
            return False
        student.grade = new_grade
        return True
