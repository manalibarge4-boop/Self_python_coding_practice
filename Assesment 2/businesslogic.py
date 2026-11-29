"""
class Student:
    def __init__(self, python_marks, java_marks, dbms_marks):
        self.python_marks = python_marks
        self.java_marks = java_marks
        self.dbms_marks = dbms_marks
    def calculate_marks(self):
        total = self.python_marks + self.java_marks + self.dbms_marks
        return total
    def caculate_percentage(self):
        percentage = self.calculate_marks() / 3
        return percentage
    def display(self):
        print("Total marks=", self.calculate_marks())
        print("Percentage=", self.caculate_percentage())
s1 = Student(80, 75, 90)
s1.display() 
"""

"""
class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance
    def deposit(self, deposit_ammount):
        self.balance = self.balance + deposit_ammount
    def withdraw(self, withdraw_ammount):
        if withdraw_ammount <= self.balance:
            self.balance = self.balance - withdraw_ammount
        else:
            print("Insufficient balance")
    def display_balance(self):
        print("Account Holder:", self.account_holder)
        print("Current Balance:", self.balance)
b1 = BankAccount("Manali", 5000)
b1.deposit(2000)
b1.withdraw(1000)
b1.display_balance()
"""

class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance

    # Getter
    def get_balance(self):
        return self.__balance

    # Setter
    def set_balance(self, new_balance):
        if new_balance >= 0:
            self.__balance = new_balance
        else:
            print("Invalid balance")

    def deposit(self, deposit_amount):
        if deposit_amount > 0:
            self.set_balance(self.get_balance() + deposit_amount)
        else:
            print("Invalid deposit amount")

    def withdraw(self, withdraw_amount):
        if withdraw_amount > 0 and withdraw_amount <= self.get_balance():
            self.set_balance(self.get_balance() - withdraw_amount)
        else:
            print("Insufficient balance or invalid amount")

    def display_balance(self):
        print("Account Holder:", self.account_holder)
        print("Current Balance:", self.get_balance())


b1 = BankAccount("Manali", 5000)

b1.deposit(2000)
b1.withdraw(1000)

b1.display_balance()
