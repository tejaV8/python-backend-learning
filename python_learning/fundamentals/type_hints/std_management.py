def calculate_average(marks: list[int]) -> float:
    return sum(marks) / len(marks)

def get_student_details(name: str, age: int) -> dict[str, str | int]:
    return {"name": name, "age": age}


marks = [85, 90, 75, 80]

print(calculate_average(marks))

print(get_student_details("Rahul", 20))
