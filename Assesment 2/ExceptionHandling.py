"""
a = 10
b = 0
print(a/b)
"""

"""
try:
    a = 10
    b = 0
    result = a/b
    print(result)
except:
    print("Cannot divide by Zero")
"""
"""
#else block
try:
    a = 10
    b = 2
    result = a/b
    print("Result:",result)
except ZeroDivisionError:
    print("can not divide by zero")
else:
    print("Calculation successful")
"""
"""
#Finally block
try:
    a = 10
    b = 0
    result = a/b
    print(result)
except ZeroDivisionError:
    print("Cannot be divided by zero")
finally:
    print("Exicution Completed Successfully")

"""
"""
#Accept input from user'

try:
    a = float(input("Enter 1st number"))
    b = float(input("Enter 2nd number"))

    result = a / b

    print("Result:", result)

except ZeroDivisionError:
    print("Cannot divide by zero")
else:
  print("No error")

finally:
    print("Calculation completed")
"""
#Custom Exception
class FailError(Exception):
    pass
marks = 25
try:
    if marks < 40:
        raise FailError("Student is fail")
    else:
        print("Student is pass")
except FailError as e:
    print(e)

class FailError(Exception):
    pass
marks = 25
try:
    if marks < 40:
        raise FailError("Student is Failed")
    else:
        print("Student is pass")
except FailError as e:
    print(e)
