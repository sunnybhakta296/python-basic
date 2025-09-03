# Description:
# This script demonstrates various concepts related to conditional statements in Python:
# - Basic if, elif, else usage
# - Nested conditions
# - Multiple conditions with logical operators (and, or)
# - Comparison operators (<, <=, >, >=, ==, !=)
# - Taking input from the user
# - Handling invalid input

# Example 1: Basic if, elif, else
age = 20
if age >= 18:
    print("You are adult")
elif age >= 13:
    print("You are teenager")
else:
    print("You are child")
# Output:
# You are adult

# Example 2: Nested conditions
age = 16
if age >= 13:
    if age >= 18:
        print("You are adult")
    else:
        print("You are teenager")
else:
    print("You are child")
# Output:
# You are teenager

# Example 3: Multiple conditions using logical operators
age = 25
has_id = True
if age >= 18 and has_id:
    print("You are allowed entry")
else:
    print("Entry not allowed")
# Output:
# You are allowed entry

# Example 4: Comparison operators
x = 10
y = 20
if x != y:
    print("x and y are not equal")
if x < y:
    print("x is less than y")
if x <= 10:
    print("x is less than or equal to 10")
# Output:
# x and y are not equal
# x is less than y
# x is less than or equal to 10

# Example 5: Input from user and handling invalid input
try:
    age = int(input("Enter your age: "))
    if age < 0:
        print("Age cannot be negative")
    elif age >= 18:
        print("You are adult")
    elif age >= 13:
        print("You are teenager")
    else:
        print("You are child")
except ValueError:
    print("Invalid input! Please enter a valid integer.")
# Output (example):
# Enter your age: abc
# Invalid input! Please enter a valid integer.
