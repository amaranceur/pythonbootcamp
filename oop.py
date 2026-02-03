class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def introduce(self):
        print("My name is", self.name)
        print("I am", self.age, "years old")

Student1 = Student("Alice", 20)
Student2 = Student("Bob", 22)

Student1.introduce()
print()
Student2.introduce()
