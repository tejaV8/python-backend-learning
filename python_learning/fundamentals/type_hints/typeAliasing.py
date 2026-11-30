from typing import TypeAlias

StudentData: TypeAlias = dict[str, str | int | float]


def display_student(student: StudentData) -> None:
    print(f"Name: {student['name']}")
    print(f"Age: {student['age']}")
    print(f"CGPA: {student['cgpa']}")


student = {
    "name": "Rahul",
    "age": 20,
    "cgpa": 8.5
}

display_student(student)
