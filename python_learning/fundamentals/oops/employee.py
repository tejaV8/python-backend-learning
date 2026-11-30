class Employee:
    raise_amt = 1.04
    num_of_emp = 0

    def __init__(self, first, last, pay):  # __init__ is like constructor
        self.first = first  # self is same like this pointer in cpp which points to current object
        self.last = last
        self.pay = pay
        self.email = first + "." + last + "@company.com"
        Employee.num_of_emp += 1

    def fullname(self):
        return "{} {}".format(self.first, self.last)

    def emp_raise(self):
        self.pay = int(self.pay * self.rasie_amt)

    @classmethod
    def set_raise_amt(cls, amt):
        cls.raise_amt = amt

    @classmethod
    def from_string(cls, emp_str):
        first, last, pay = emp_str.split("-")
        return cls(first, last, pay)

    @staticmethod
    def is_workday(day):
        if day.weekday() == 5 or day.weekday() == 6:
            return False
        return True


emp1 = Employee("Corey", "Babai", 50000)
emp2 = Employee("Relangi", "Maya", 100000)

# print(emp1.email)
# print(emp2.email)

# print(emp1.fullname()) # Employee.fullname(emp1) is same
# print(emp2.fullname())

# print(emp1.pay)
# emp1.emp_raise()
# print(emp1.pay)

# print(emp1.__dict__)
# print(Employee.__dict__)


# print(emp1.raise_amt)
# print(emp2.raise_amt)
# print(Employee.raise_amt)

# emp1.set_raise_amt(1.05)

# print(emp1.raise_amt)
# print(emp2.raise_amt)
# print(Employee.raise_amt)


# emp1_str = 'John-Doe-5000'
# emp2_str = 'Alpha-lace-5000'

# new_emp1 = Employee.from_string(emp1_str)

# print(new_emp1.email)
# print(new_emp1.pay)

import datetime

my_date = datetime.date(2016, 7, 18)

print(Employee.is_workday(my_date))
