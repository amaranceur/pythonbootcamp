class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def drive(self):
        print(self.brand, "is driving!")

# Create objects
car1 = Car("Toyota", "Red")
car2 = Car("BMW", "Blue")

car1.drive()
car2.drive()
