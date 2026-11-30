class Address:
    def __init__(self, city, pincode):
        self.city = city
        self.pincode = pincode
    def display_address(self):
        print("City:", self.city)
        print("Pincode:", self.pincode)
class Student:
    def __init__(self, name, city, pincode):
        self. name = name
        self.address = Address(city, pincode)
    def display(self):
        print("Student name:", self.name)
        self.address.display_address()
s1 = Student("Manali", "satara", 415003)
s1.display()