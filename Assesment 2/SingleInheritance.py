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
    def display_student(self):
        self.display_person()
        print("Roll No:", self.rollno)
s1 = Student("Manali", 22, 101)
s1.display_student()