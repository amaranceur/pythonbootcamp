numbers = [10, 20, 30, 40]

print("First element:", numbers[0])
print("Last element:", numbers[-1])

numbers.append(50)
print("After adding 50:", numbers)

numbers.remove(20)
print("After removing 20:", numbers)

print("List length:", len(numbers))

print("\nFor loop with list:")
for n in numbers:
    print(n)

sentence = "Python is fun"
words = sentence.split()
print("\nOriginal string:", sentence)
print("List from split:", words)

css_data = "red,green,blue"
colors = css_data.split(",")
print("Split by comma:", colors)
