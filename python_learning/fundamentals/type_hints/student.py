from typing import TypeAlias, TypedDict


class Student(TypedDict):
    name: str
    age: int
    cgpa: float


StudentList: TypeAlias = list[Student]


def add_student(students: StudentList, name: str, age: int, cgpa: float) -> bool:
    clean_name = name.strip()

    # 1. Validate age and CGPA ranges
    if not (16 < age < 100) or not (0.0 <= cgpa <= 10.0):
        print("Invalid age or CGPA.")
        return False

    # 2. Check if name is unique (case-insensitive)
    if any(s['name'].strip().lower() == clean_name.lower() for s in students):
        print(f"Student '{clean_name}' already exists.")
        return False

    # 3. Create and append only after all checks pass
    student: Student = {
        "name": clean_name,
        "age": age,
        "cgpa": cgpa
    }
    students.append(student)
    return True

def display_students(students: StudentList) -> None:
    for student in students:
        print(
            f"Name: {student['name']}, "
            f"Age: {student['age']}, "
            f"CGPA: {student['cgpa']}"
        )

def find_student(students: StudentList, name: str) -> Student | None:
    for student in students:
        if student['name'].lower() == name.lower():
            return student

    return None


def calculate_average(students: StudentList) -> float:

    if not students:
        return 0.0

    total = sum(student['cgpa'] for student in students)

    return total / len(students)


students: StudentList = []

add_student(students, "Rahul", 20, 8.5)
add_student(students, "Arjun", 21, 8.2)
add_student(students, "Priya", 20, 9.1)

display_students(students)

print("\nSearch:", find_student(students, "rahul"))
print("Average CGPA:", calculate_average(students))
