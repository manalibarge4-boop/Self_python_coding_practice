
# Program: Getter and Setter in Python
# Concept: Encapsulation in Object-Oriented Programming

class Student:

    # Constructor to initialize student details
    def __init__(self, name, rollno, marks):

        self.name = name
        self.rollno = rollno

        # Private variable
        self.__marks = marks

    # Getter method to access private marks
    def get_marks(self):

        return self.__marks

    # Setter method to update private marks
    def set_marks(self, new_marks):

        # Validating the marks before updating
        if new_marks >= 0 and new_marks <= 100:

            self.__marks = new_marks

            print("Marks updated successfully!")

        else:

            print("Invalid marks! Enter marks between 0 and 100.")

    # Method to display student details
    def display(self):

        print("\n----- STUDENT DETAILS -----")

        print("Student Name:", self.name)
        print("Roll Number:", self.rollno)
        print("Student Marks:", self.__marks)

    # Method to calculate grade
    def calculate_grade(self):

        if self.__marks >= 90:

            return "A+ Grade"

        elif self.__marks >= 80:

            return "A Grade"

        elif self.__marks >= 70:

            return "B Grade"

        elif self.__marks >= 60:

            return "C Grade"

        elif self.__marks >= 40:

            return "Pass"

        else:

            return "Fail"


# Main Program

print("================================")
print("     GETTER AND SETTER DEMO")
print("================================")

# Creating Student object
s1 = Student("Manali", 101, 85)

# Displaying original student details
print("\nOriginal Student Information:")

s1.display()

# Using Getter method
print("\n----- GETTER METHOD -----")

print("Current Marks:", s1.get_marks())

# Using Setter method
print("\n----- SETTER METHOD -----")

s1.set_marks(95)

# Displaying updated marks using Getter
print("Updated Marks:", s1.get_marks())

# Displaying updated student details
print("\nUpdated Student Information:")

s1.display()

# Calculating grade
print("\n----- STUDENT RESULT -----")

print("Student Grade:", s1.calculate_grade())

# Trying to set invalid marks
print("\n----- VALIDATION CHECK -----")

s1.set_marks(120)

# Displaying final marks
print("Final Marks:", s1.get_marks())

print("\nProgram executed successfully!")
