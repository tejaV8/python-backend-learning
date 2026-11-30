def find_student(student_id: int) -> str | None:
    return students.get(student_id)

students = {
    101: "Rahul",
    102: "Arjun",
    103: "Priya"
}

print(find_student(102))
print(find_student(999))
