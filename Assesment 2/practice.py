class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth
    def calculate_area(self):
        self.area = self.length * self.breadth
    def display(self):
        print("Area:", self.area)
R1 = Rectangle(10, 5)
R1.calculate_area()
R1.display()