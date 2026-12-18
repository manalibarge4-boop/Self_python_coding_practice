class Student:
    def __init__(self): #Constructor, self refers to current object
        self.name = "Manali"
        self.roll_no = 101
    def display(self):
        print("Name: ", self.name)
        print("Roll_no: ", self.roll_no)
s1 = Student() #s1 is object of student class
s1.display()
