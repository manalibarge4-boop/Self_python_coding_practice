"""
try:
    a = 10
    b = 0
    result = a/b
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print("calculation successful")
finally:
    print("Program execution completed")
 """
class InsufficientBalanceError(Exception):
    pass

try:
    balance = 5000

    amount = int(input("Enter withdrawal amount: "))

    if amount > balance:
        raise InsufficientBalanceError("Insufficient balance!")

    balance = balance - amount

    print("Withdrawal successful!")
    print("Remaining balance:", balance)

except InsufficientBalanceError as e:
    print("Error:", e)

except ValueError:
    print("Please enter a valid number.")   