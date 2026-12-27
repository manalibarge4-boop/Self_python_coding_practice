"""
#Constructor without parameter
class Student:
    def __init__(self):
        self.name = "Manali"
        self.rollno = 101
    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.rollno)
s1 = Student()
s1.display()
"""
"""
#Constructor with parameter
class Student:
    def __init__(self, name):
        self.name = name
s1 = Student("Priya")
s2 = Student("Amit")

print(s1.name)
print(s2.name)
"""
"""
#Parameterized Constructor
class Student:
    def __init__(self, name, rollno, marks):
        self.name = name
        self.rollno = rollno
        self.marks = marks
    def display(self):
        print("Name:", self.name)
        print("Rollno:", self.rollno)
        print("Marks:", self.marks)
s1 = Student("Manali", 101, 85)
s2 = Student("Gouri", 102, 95)
s3 = Student("Priya", 103, 100)
s1.display()
s2.display()
print(s3.marks)
"""
"""
#Methods in a class
class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth
    def calculate_area(self):
        self.area = self.length * self.breadth
    def display(self):
        print("Area:", self.area)
R1 = Rectangle(10, 5)
R1.calculate_area()
R1.display()
"""

#Create a class named employee with:
#1 Accepting employee name and salary
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
e1 = Employee("Manali", 80000)
e2 = Employee("Gouri", 50000)

e1.display()
e2.display()



