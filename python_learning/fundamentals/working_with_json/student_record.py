import json
import os

FILE_NAME = "students.json"

def load_records():
    """Load student records from students.json, handling missing or corrupt files."""
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (FileNotFoundError, json.JSONDecodeError):
        print("Warning: Could not read existing records. Starting with an empty list.")
        return []


def save_records(students):
    """Save the list of student dictionaries to students.json."""
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)
    except IOError as e:
        print(f"Error saving records to file: {e}")


def get_valid_int(prompt, min_val=None, max_val=None):
    """Prompt the user until a valid integer within optional bounds is entered."""
    while True:
        try:
            value = int(input(prompt).strip())
            if min_val is not None and value < min_val:
                print(f"Value must be at least {min_val}.")
                continue
            if max_val is not None and value > max_val:
                print(f"Value must be at most {max_val}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a valid integer.")


def get_valid_float(prompt, min_val=0.0, max_val=100.0):
    """Prompt the user until a valid float within bounds is entered."""
    while True:
        try:
            value = float(input(prompt).strip())
            if value < min_val or value > max_val:
                print(f"Value must be between {min_val} and {max_val}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def get_non_empty_string(prompt):
    """Prompt the user until a non-empty string is entered."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def find_student_by_id(students, student_id):
    """Return the student dictionary matching student_id, or None if not found."""
    for student in students:
        if student["student_id"] == student_id:
            return student
    return None


def add_student(students):
    """Add a new student record after validating inputs and checking for duplicate IDs."""
    print("\n--- Add Student ---")
    student_id = get_valid_int("Enter Student ID: ", min_val=1)

    if find_student_by_id(students, student_id) is not None:
        print(f"Error: Student ID {student_id} already exists.")
        return

    name = get_non_empty_string("Enter Name: ")
    age = get_valid_int("Enter Age: ", min_val=5, max_val=120)
    course = get_non_empty_string("Enter Course: ")
    marks = get_valid_float("Enter Marks (0-100): ", min_val=0.0, max_val=100.0)

    new_student = {
        "student_id": student_id,
        "name": name,
        "age": age,
        "course": course,
        "marks": marks,
    }

    students.append(new_student)
    save_records(students)
    print(f"Student '{name}' (ID: {student_id}) added successfully!")


def view_all_students(students):
    """Display all registered student records in a formatted table."""
    print("\n--- All Student Records ---")
    if not students:
        print("No student records found.")
        return

    print(f"{'ID':<10} {'Name':<20} {'Age':<6} {'Course':<22} {'Marks':<8}")
    print("-" * 68)
    for student in students:
        print(
            f"{student['student_id']:<10} "
            f"{student['name']:<20} "
            f"{student['age']:<6} "
            f"{student['course']:<22} "
            f"{student['marks']:<8.2f}"
        )


def search_student(students):
    """Search for a student by ID and print their complete details."""
    print("\n--- Search Student ---")
    if not students:
        print("No student records available to search.")
        return

    student_id = get_valid_int("Enter Student ID to search: ", min_val=1)
    student = find_student_by_id(students, student_id)

    if student:
        print("\nStudent Found:")
        print(f"  Student ID : {student['student_id']}")
        print(f"  Name       : {student['name']}")
        print(f"  Age        : {student['age']}")
        print(f"  Course     : {student['course']}")
        print(f"  Marks      : {student['marks']}")
    else:
        print(f"Error: Student with ID {student_id} not found.")


def update_student(students):
    """Update an existing student's Name, Age, Course, or Marks."""
    print("\n--- Update Student ---")
    if not students:
        print("No student records available to update.")
        return

    student_id = get_valid_int("Enter Student ID to update: ", min_val=1)
    student = find_student_by_id(students, student_id)

    if not student:
        print(f"Error: Student with ID {student_id} not found.")
        return

    print(f"\nUpdating record for {student['name']} (ID: {student_id})")
    print("1. Update Name")
    print("2. Update Age")
    print("3. Update Course")
    print("4. Update Marks")
    print("5. Cancel")

    choice = input("Select field to update (1-5): ").strip()

    if choice == "1":
        student["name"] = get_non_empty_string("Enter new Name: ")
    elif choice == "2":
        student["age"] = get_valid_int("Enter new Age: ", min_val=5, max_val=120)
    elif choice == "3":
        student["course"] = get_non_empty_string("Enter new Course: ")
    elif choice == "4":
        student["marks"] = get_valid_float("Enter new Marks (0-100): ", min_val=0.0, max_val=100.0)
    elif choice == "5":
        print("Update cancelled.")
        return
    else:
        print("Invalid choice. Update cancelled.")
        return

    save_records(students)
    print("Student record updated successfully!")


def delete_student(students):
    """Delete a student record by Student ID."""
    print("\n--- Delete Student ---")
    if not students:
        print("No student records available to delete.")
        return

    student_id = get_valid_int("Enter Student ID to delete: ", min_val=1)
    student = find_student_by_id(students, student_id)

    if student:
        students.remove(student)
        save_records(students)
        print(f"Student record (ID: {student_id}) deleted successfully!")
    else:
        print(f"Error: Student with ID {student_id} not found.")


def display_menu():
    """Display the main menu options."""
    print("\n========== STUDENT RECORD MANAGEMENT SYSTEM ==========")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")


def main():
    """Main program loop."""
    students = load_records()

    while True:
        display_menu()
        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_all_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            print("Exiting Student Record Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()
