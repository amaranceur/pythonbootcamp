
name = input("Enter your name: ")  
print("Hello, " + name + "!")

age = int(input("Enter your age: "))  
print(f"You are {age} years old.")

height = float(input("Enter your height in meters (e.g., 1.75): "))  
print(f"Your height is {height} meters.")

numbers_input = input("Enter some numbers separated by spaces: ")

numbers = []
for num in numbers_input.split():
    numbers.append(int(num))

print("You entered the list:", numbers)


print(f"Sum of your numbers: {sum(numbers)}")
print(f"Average of your numbers: {sum(numbers)/len(numbers):.2f}")
