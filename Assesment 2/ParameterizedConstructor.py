class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks
    def display(self):
        print("Name:",self.name)
        print("Roll_no", self.roll_no)
        print("Marks:", self.marks)
s1 = Student("Manali", 101, 85)
s2 = Student("Gouri", 102, 70)
s3 = Student("Priya", 103, 90)

s1.display()
s2.display()
print(s3.marks)