"""
class Student:
    def __init__(self, name, rollno, marks):
        self.__name = name
        self.__rollno = rollno
        self.__marks = marks
    def set_data(self, new_name, new_rollno, new_marks):
        self.__name = new_name
        self.__rollno = new_rollno
        self.__marks = new_marks
    def get_data(self):
        print("Name:", self.__name)
        print("RollNo:", self.__rollno)
        print("Marks:", self.__marks)
s1 = Student("Manali", 101, 85)
s1.get_data()

s1.set_data("Gouri", 102, 80)
s1.get_data()
"""

"""
class Employee:
  def __init__(self, empid, name, salary):
    self.__empid = empid
    self.__name = name
    self.__salary = salary
  def set_data(self, new_empid, new_name, new_salary):
    self.__empid = new_empid
    self.__name = new_name
    self.__salary = new_salary
  def get_data(self):
    print("EmployeeID:", self.__empid)
    print("Name:", self.__name)
    print("Salary:", self.__salary)
e1 = Employee(101, "Manali", 70000)
e1.get_data()
e1.set_data(102, "Gouri", 60000)
e1.get_data()
"""

#Using separate get-set method
class Employee:
    def __init__(self, empid, name, salary):
        self.__empid = empid
        self.__name = name
        self.__salary = salary

    # Setter methods
    def set_empid(self, new_empid):
        self.__empid = new_empid

    def set_name(self, new_name):
        self.__name = new_name

    def set_salary(self, new_salary):
        self.__salary = new_salary

    # Getter methods
    def get_empid(self):
        return self.__empid

    def get_name(self):
        return self.__name

    def get_salary(self):
        return self.__salary


e1 = Employee(101, "Manali", 70000)

print("Employee ID:", e1.get_empid())
print("Name:", e1.get_name())
print("Salary:", e1.get_salary())

e1.set_salary(80000)

print("Updated Salary:", e1.get_salary())