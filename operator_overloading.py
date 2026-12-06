
# Program: Operator Overloading in Python
# Demonstrating arithmetic and comparison operators

class Student:

    # Constructor to initialize student details
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # Method to display student information
    def display(self):
        print("Student Name:", self.name)
        print("Student Marks:", self.marks)

    # Overloading + operator
    # Adds the marks of two student objects
    def __add__(self, other):
        return self.marks + other.marks

    # Overloading - operator
    # Finds the difference between two students' marks
    def __sub__(self, other):
        return self.marks - other.marks

    # Overloading * operator
    # Multiplies the marks of two student objects
    def __mul__(self, other):
        return self.marks * other.marks

    # Overloading / operator
    # Divides the marks of two student objects
    def __truediv__(self, other):
        if other.marks == 0:
            return "Division by zero is not possible"
        return self.marks / other.marks

    # Overloading > operator
    # Checks which student has higher marks
    def __gt__(self, other):
        return self.marks > other.marks

    # Overloading < operator
    # Checks which student has lower marks
    def __lt__(self, other):
        return self.marks < other.marks

    # Overloading == operator
    # Checks whether both students have equal marks
    def __eq__(self, other):
        return self.marks == other.marks


# Creating two Student objects
s1 = Student("Manali", 85)
s2 = Student("Gouri", 75)


# Displaying student details
print("----- STUDENT DETAILS -----")

s1.display()

print()

s2.display()


# Performing arithmetic operations
print("\n----- ARITHMETIC OPERATIONS -----")

# Calls __add__()
print("Addition of marks:", s1 + s2)

# Calls __sub__()
print("Difference of marks:", s1 - s2)

# Calls __mul__()
print("Multiplication of marks:", s1 * s2)

# Calls __truediv__()
print("Division of marks:", s1 / s2)


# Performing comparison operations
print("\n----- COMPARISON OPERATIONS -----")

# Calls __gt__()
print("Is Manali's marks greater than Gouri's?", s1 > s2)

# Calls __lt__()
print("Is Manali's marks less than Gouri's?", s1 < s2)

# Calls __eq__()
print("Are both students' marks equal?", s1 == s2)


# Finding the student with the highest marks
print("\n----- RESULT -----")

if s1 > s2:
    print(s1.name, "has scored higher marks.")
elif s1 < s2:
    print(s2.name, "has scored higher marks.")
else:
    print("Both students have scored equal marks.")
