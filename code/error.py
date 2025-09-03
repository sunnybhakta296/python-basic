"""
Exception Handling in Python

This script demonstrates basic exception handling using try, except, and finally blocks.
It also shows how to handle specific exceptions, use else blocks, and raise exceptions.
"""

# Basic try-except-finally example
try:
    # Attempt division by zero
    result = 10 / 0
except Exception as e:
    # Handle any exception and print error message
    print(f"Error: {e}")
finally:
    # This block always executes
    print("Finally Block")

# Output:
# Error: division by zero
# Finally Block

# Handling specific exceptions
try:
    num = int("abc")  # ValueError
except ValueError as ve:
    print(f"ValueError: {ve}")

# Output:
# ValueError: invalid literal for int() with base 10: 'abc'

# Using else block (executes if no exception occurs)
try:
    result = 10 / 2
except ZeroDivisionError:
    print("Cannot divide by zero.")
else:
    print(f"Division successful: {result}")

# Output:
# Division successful: 5.0

# Raising exceptions manually
def check_positive(n):
    if n < 0:
        raise ValueError("Number must be positive")
    return n

try:
    check_positive(-5)
except ValueError as ve:
    print(f"Raised Exception: {ve}")

# Output:
# Raised Exception: Number must be positive
