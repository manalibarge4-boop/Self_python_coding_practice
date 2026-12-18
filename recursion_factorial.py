
# Program: Find Factorial of a Number Using Recursion
# Concept: Recursive Function

# Function to calculate factorial
def factorial(num):

    # Base Case:
    # If number is 0 or 1, return 1
    # This stops the recursive function calls
    if num == 0 or num == 1:
        return 1

    # Recursive Case:
    # Function calls itself with num - 1
    else:
        return num * factorial(num - 1)


# Function to display the recursive calculation
def display_calculation(num):

    print("\nRecursive Calculation:")

    for i in range(num, 0, -1):
        if i == 1:
            print(i, end=" = ")
        else:
            print(i, end=" * ")

    print("1")


# Main program
print("================================")
print("     FACTORIAL CALCULATOR")
print("================================")

# Taking input from user
number = int(input("Enter a positive number: "))

# Checking whether the number is valid
if number < 0:

    print("Factorial is not defined for negative numbers.")

else:

    # Calling the factorial function
    result = factorial(number)

    # Displaying the result
    print("\nNumber:", number)
    print("Factorial:", result)

    # Displaying calculation
    if number > 0:
        display_calculation(number)
    else:
        print("\nFactorial of 0 is 1.")

    print("\nProgram executed successfully!")
