"""
Demonstrates various Python function features:
- Multiple return values
- *args and **kwargs
- Default arguments
- Keyword-only arguments
- Lambda functions
- List comprehensions
- Docstrings
"""

# 1. Multiple return values
def mulreturn():
    """Returns two integers as a tuple."""
    return 4, 5

a, b = mulreturn()  # Unpacks the returned tuple
print("Multiple return values:", a, b)  # Output: 4 5

# Output:
# Multiple return values: 4 5

# 2. *args example
def args(*arg):
    """Accepts variable number of arguments and returns their sum."""
    print("Arguments received (*args):", arg)
    return sum(arg)

print("Sum using *args:", args(1, 2, 3, 4, 5))  # Output: 15

# Output:
# Arguments received (*args): (1, 2, 3, 4, 5)
# Sum using *args: 15

# 3. **kwargs example
def kwargs(**kwarg):
    """Accepts variable keyword arguments and prints them."""
    print("Keyword arguments received (**kwargs):", kwarg)
    for key, value in kwarg.items():
        print(f"{key}: {value}")
    return True

print("Return value from kwargs:", kwargs(name="Alice", age=25, city="New York"))

# Output:
# Keyword arguments received (**kwargs): {'name': 'Alice', 'age': 25, 'city': 'New York'}
# name: Alice
# age: 25
# city: New York
# Return value from kwargs: True

# 4. Default arguments
def greet(name, msg="Hello"):
    """Greets a person with a message. 'msg' has a default value."""
    print(f"{msg}, {name}!")

greet("Sunny")           # Output: Hello, Sunny!
greet("Sunny", "Hi")     # Output: Hi, Sunny!

# Output:
# Hello, Sunny!
# Hi, Sunny!

# 5. Keyword-only arguments
def divide(a, b, *, precision=2):
    """Divides a by b and returns result rounded to 'precision' decimal places."""
    return round(a / b, precision)

print("Division with keyword-only argument:", divide(5, 2))              # Output: 2.5
print("Division with precision=4:", divide(5, 2, precision=4))           # Output: 2.5

# Output:
# Division with keyword-only argument: 2.5
# Division with precision=4: 2.5

# 6. Lambda function example
lambdaAdd = lambda a, b: a + b
print("Lambda add:", lambdaAdd(1, 2))  # Output: 3

# Output:
# Lambda add: 3

# 7. List comprehension with condition
nms = [1, 2, 3, 4]
res = [x**2 for x in nms if x % 2 == 0]
print("List comprehension (squares of even numbers):", res)  # Output: [4, 16]

# Output:
# List comprehension (squares of even numbers): [4, 16]

# 8. Function with docstring
def square(x):
    """
    Returns the square of x.
    Example:
        square(3) -> 9
    """
    return x * x

print("Square of 3:", square(3))  # Output: 9

# Output:
# Square of 3: 9
