"""
class Calculator:
    def add(self, a, b):
        print("Addition", a + b)
c1 = Calculator()
c1.add(10, 20)
"""
"""
class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth
    def calculate_area(self):
        self.area = self.length * self.breadth
    def display(self):
        print("area=", self.area)
r1 = Rectangle(10, 5)
r1.calculate_area()
r1.display()
"""
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def display(self):
        print("Name:", self.name)
        print("salay:", self.salary)
e1 = Employee("Manali", 80000)
e2 = Employee("Gouri", 50000)

e1.display()
e2.display()