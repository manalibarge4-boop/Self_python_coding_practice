class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display_person(self):
        print("Name:", self.name)
        print("Age:", self.age)
class Student(Person):
    def __init__(self, name, age, rollno):
        super().__init__(name, age)
        self.rollno = rollno
    def display(self):
        self.display_person()
        print("rollno:", self.rollno)
s1 = Student("Manali", 23, 101)
s1.display()