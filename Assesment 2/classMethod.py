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