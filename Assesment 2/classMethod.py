"""
class Student:
    count = 0

    def __init__(self, name):
        self.name = name
        Student.count += 1
    @classmethod
    def display_count(cls):
        print("Total student", cls.count)
s1 = Student("manali")
s2 = Student("gouri")
s3 = Student("atharva")
Student.display_count()
"""
class Employee:
    company = "TCS"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company

    @classmethod
    def display_company(cls):
        print("Company Name:", cls.company)


e1 = Employee("Manali", 50000)

Employee.display_company()

Employee.change_company("Infosys")

Employee.display_company()