student_marks = {
    "Rahul": 85,
    "Arjun": 32,
    "Priya": 92,
    "Sneha": 67,
    "Kiran": 45
}


moreThan40 = {name: mark for name, mark in student_marks.items() if mark >= 40}
print(moreThan40)


updated_marks = list(map(lambda mark: mark + 5, student_marks.values()))
print(updated_marks)

# 2. Use zip() to combine student names with their updated marks
combined_students = list(zip(student_marks.keys(), updated_marks))
print(combined_students)

# 3. Use filter() to identify students who scored at least 75
top_students = list(filter(lambda student: student[1] >= 75, combined_students))
print(top_students)

# 4. Use lambda to sort students by marks in descending order
sorted_top_students = sorted(
    top_students, key=lambda student: student[1], reverse=True
)

print(sorted_top_students)

# 5. Display the final results
print("Students scoring 75 or above (with grace marks):")
for name, mark in sorted_top_students:
  print(f"{name}: {mark}")
