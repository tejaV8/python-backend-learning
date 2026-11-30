
class Employee:
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id

    def calculate_salary(self):
        return 0

    def display_details(self):
        print("Name:", self.name)
        print("Employee ID:", self.employee_id)
        print("Salary:", self.calculate_salary())


class FullTimeEmployee(Employee):
    def __init__(self, name, employee_id, salary, bonus):
        super().__init__(name, employee_id)
        self.salary = salary
        self.bonus = bonus

    def calculate_salary(self):
        return self.salary + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, name, employee_id, hours_worked, hourly_rate):
        super().__init__(name, employee_id)
        self.hours_worked = hours_worked
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.hours_worked * self.hourly_rate


emp1 = FullTimeEmployee("Rahul", 101, 30000, 5000)
emp2 = PartTimeEmployee("Arjun", 102, 80, 200)

print("\n========== FULL TIME EMPLOYEE ==========")
emp1.display_details()

print("\n========== PART TIME EMPLOYEE ==========")
emp2.display_details()
