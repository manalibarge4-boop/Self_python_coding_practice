class Student:
    def __init__(self, marks):
        self.__marks = marks
    @property
    def marks(self):
        return self.__marks
    @marks.setter
    def marks(self, new_marks):
        if new_marks >= 0 and new_marks <= 100:
            self.__marks = new_marks
        else:
            print("Invalid marks")
s1 = Student(80)
print("Marks", s1.marks)
s1.marks = 90
print("Updated marks:", s1.marks)