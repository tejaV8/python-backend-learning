class Student:
    def __init__(self):
        self.name = ""
        self.roll_number = ""
        self.marks = []

    def input_details(self):
        while True:
            self.name = input("Enter student name: ").strip()
            if self.name:
                break
            print("Error: Name cannot be empty. Please try again.")

        while True:
            self.roll_number = input("Enter roll number: ").strip()
            if self.roll_number:
                break
            print("Error: Roll number cannot be empty. Please try again.")

        print("\nEnter marks for 5 subjects:\n")
        self.marks = []
        
        for i in range(1, 6):
           while True:
               try:
                   mark_input = input(f"Subject {i}: ").strip()
                   mark = float(mark_input)
                    
                   if 0 <= mark <= 100:
                       self.marks.append(int(mark) if mark.is_integer() else mark)
                       break
                   else:
                       print("Error: Marks must be between 0 and 100.")
               except ValueError:
                   print("Error: Invalid input. Please enter a numeric value.")
    
    def calculate_average(self):
        if not self.marks:
            return 0.0
        return sum(self.marks) / len(self.marks)
    
    def get_result(self):
        if all(mark >= 35 for mark in self.marks):
            return "PASS"
        return "FAIL"

    def display_details(self):
        average = self.calculate_average()
        result = self.get_result()

        print("\n========== STUDENT REPORT ==========\n")
        print(f"{'Name':<14}: {self.name}")
        print(f"{'Roll Number':<14}: {self.roll_number}")
        
        for index, mark in enumerate(self.marks, start=1):
            print(f"{f'Subject {index}':<14}: {mark}")
            
        print(f"\n{'Average Marks':<14}: {average:.2f}")
        print(f"{'Result':<14}: {result}\n")


if __name__ == "__main__":
    student = Student()
    student.input_details()
    student.display_details()