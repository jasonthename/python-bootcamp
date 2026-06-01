# Libraries - A library is a collection of pre-written code that can be used to perform common tasks.
import math

# Ways to print in Python
print("Hello, World!")

print("Hello, " + "World!")
print("Hello, World!", end="\n\n")  # This will print with an extra newline

print(f"The value of pi is approximately {math.pi}")  # Using f-string for formatted output

# Numbers - Python has several types of numbers, including integers, floating-point numbers, and complex numbers.
integer_number = 42
floating_point_number = 3.14
complex_number = 2 + 3j
print("Integer:", integer_number)
print("Floating-point:", floating_point_number)
print("Complex:", complex_number)

#Comments - A comment is a line of text in a program that is ignored by the computer. 
# It is used to explain what the code does.

'''
This is a multi-line comment. It can be used to write longer explanations 
or to comment out multiple lines of code at once.
'''

# Functions - A function is a block of code that performs a specific task.
def greet(name):
    return f"Hello, {name}!"

def add(a, b):
    return a + b

print(greet("Alice"))
print(add(5, 10))
print(math.sqrt(16))

# Variables - A variable is a named location in memory that can store a value.
x = 5
y = 10
z = x + y
print("The sum of x and y is:", z)

first_name = "John"
last_name = "Doe"
full_name = first_name + " " + last_name
print("Full Name:", full_name)

# Operators - An operator is a symbol that performs a specific operation on one or more operands.
a = 10
b = 3
print("Addition:", a + b)  # Addition
print("Subtraction:", a - b)  # Subtraction
print("Multiplication:", a * b)  # Multiplication
print("Division:", a / b)  # Division
print("Modulus:", a % b)  # Modulus
print("Exponentiation:", a ** b) # Exponentiation

# Comparison operators
print("Equal to:", a == b)  # Equal to
print("Not equal to:", a != b)  # Not equal to
print("Greater than:", a > b)  # Greater than
print("Less than:", a < b)  # Less than
print("Greater than or equal to:", a >= b)  # Greater than or equal to
print("Less than or equal to:", a <= b)  # Less than or equal to

# Control Flow - Control flow statements are used to control the flow of execution in a program.
# If statement
age = 18
if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")

# Else if statement
score = 85
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: F")

# Loops - A loop is a control flow statement that allows you to repeat a block of code multiple times.
# For loop
for i in range(0, 5):
    print("Iteration: ", i)

# While loop
count = 0
while count < 5:
    print("Count: ", count)
    count += 1

# Data Structures - A data structure is a way of organizing and storing data in a computer so that it can be accessed and modified efficiently.
# List - A list is a collection of items that are ordered and changeable.
my_list = [1, 2, 3, 4, 5]
print("List:", my_list)
my_list.append(6)  # Adding an item to the list
print("Updated List:", my_list)

# Tuple - A tuple is a collection of items that are ordered and unchangeable.
my_tuple = (1, 2, 3, 4, 5)
print("Tuple:", my_tuple)

# Dictionary - A dictionary is a collection of key-value pairs that are unordered and changeable.
my_dict = {"name": "Alice", "age": 30, "city": "New York"}
print("Dictionary:", my_dict)
my_dict["age"] = 31  # Updating a value in the dictionary
print("Updated Dictionary:", my_dict)

# Arrays - An array is a collection of items that are ordered and changeable, and all items must be of the same type.
import array
my_array = array.array('i', [1, 2, 3, 4, 5])
print("Array:", my_array)
my_array.append(6)  # Adding an item to the array
print("Updated Array:", my_array)

# Object-Oriented Programming (OOP) - OOP is a programming paradigm that uses objects and classes to organize code.
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        return f"Hello, my name is {self.name} and I am {self.age} years old."
    
person1 = Person("Alice", 30)
print(person1.greet())
person1.age = 31  # Updating the age attribute
print(person1.greet())

if __name__ == "__main__":
    print("This code is being run directly.")

# References
# https://www.w3schools.com/python/