# Python Interview Questions, Answers, Descriptions, and Code Examples

Below are 200 Python interview questions with brief answers, descriptions, and code examples.

---

### 1. What is Python?

**Description:**  
Python is a high-level, interpreted, general-purpose programming language.

**Answer:**  
Python emphasizes code readability and supports multiple programming paradigms.

**Code Example:**
```python
print("Hello, World!")
```

---

### 2. What are Python's key features?

**Description:**  
Python is known for simplicity, readability, and versatility.

**Answer:**  
Key features include dynamic typing, interpreted execution, and extensive libraries.

**Code Example:**
```python
x = 10
print(type(x))
```

---

### 3. What is PEP 8?

**Description:**  
PEP 8 is Python's style guide for writing readable code.

**Answer:**  
It provides conventions for code layout and formatting.

**Code Example:**
```python
def my_function():
    pass  # Function body
```

---

### 4. How do you declare a variable in Python?

**Description:**  
Variables are declared by assignment.

**Answer:**  
No explicit type declaration is needed.

**Code Example:**
```python
name = "Alice"
```

---

### 5. What is a list in Python?

**Description:**  
A list is a mutable, ordered collection.

**Answer:**  
Lists can store heterogeneous items.

**Code Example:**
```python
my_list = [1, "two", 3.0]
```

---

### 6. How do you append an item to a list?

**Description:**  
Use the `append()` method.

**Answer:**  
It adds an item to the end of the list.

**Code Example:**
```python
my_list.append(4)
```

---

### 7. What is a tuple?

**Description:**  
A tuple is an immutable, ordered collection.

**Answer:**  
Tuples are defined using parentheses.

**Code Example:**
```python
my_tuple = (1, 2, 3)
```

---

### 8. How do you create a dictionary?

**Description:**  
Dictionaries store key-value pairs.

**Answer:**  
Use curly braces `{}`.

**Code Example:**
```python
my_dict = {"name": "Bob", "age": 25}
```

---

### 9. How do you access dictionary values?

**Description:**  
Use the key inside square brackets.

**Answer:**  
Returns the value for the given key.

**Code Example:**
```python
print(my_dict["name"])
```

---

### 10. What is a set?

**Description:**  
A set is an unordered collection of unique items.

**Answer:**  
Defined using curly braces.

**Code Example:**
```python
my_set = {1, 2, 3}
```

---

### 11. How do you add an item to a set?

**Description:**  
Use the `add()` method.

**Answer:**  
Adds an item if not present.

**Code Example:**
```python
my_set.add(4)
```

---

### 12. What is slicing?

**Description:**  
Slicing extracts a portion of a sequence.

**Answer:**  
Use `[start:stop:step]` syntax.

**Code Example:**
```python
my_list = [0, 1, 2, 3, 4]
print(my_list[1:4])
```

---

### 13. What is list comprehension?

**Description:**  
A concise way to create lists.

**Answer:**  
Uses `[expression for item in iterable]`.

**Code Example:**
```python
squares = [x*x for x in range(5)]
```

---

### 14. How do you define a function?

**Description:**  
Use the `def` keyword.

**Answer:**  
Functions encapsulate reusable code.

**Code Example:**
```python
def greet(name):
    print(f"Hello, {name}")
```

---

### 15. What is a lambda function?

**Description:**  
An anonymous, inline function.

**Answer:**  
Defined using `lambda` keyword.

**Code Example:**
```python
add = lambda x, y: x + y
```

---

### 16. What is the difference between `==` and `is`?

**Description:**  
`==` checks value equality, `is` checks identity.

**Answer:**  
`is` compares object references.

**Code Example:**
```python
a = [1, 2]
b = [1, 2]
print(a == b)  # True
print(a is b)  # False
```

---

### 17. What is a module?

**Description:**  
A file containing Python code.

**Answer:**  
Modules organize code into reusable files.

**Code Example:**
```python
import math
print(math.sqrt(16))
```

---

### 18. How do you handle exceptions?

**Description:**  
Use `try`, `except` blocks.

**Answer:**  
Catches and handles errors.

**Code Example:**
```python
try:
    x = 1 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")
```

---

### 19. What is a class?

**Description:**  
A blueprint for creating objects.

**Answer:**  
Classes encapsulate data and behavior.

**Code Example:**
```python
class Person:
    def __init__(self, name):
        self.name = name
```

---

### 20. What is inheritance?

**Description:**  
A way to derive new classes from existing ones.

**Answer:**  
Supports code reuse.

**Code Example:**
```python
class Student(Person):
    pass
```

---

### 21. What is polymorphism?

**Description:**  
Ability to use different classes interchangeably.

**Answer:**  
Methods can be overridden.

**Code Example:**
```python
class Animal:
    def speak(self):
        print("Animal speaks")

class Dog(Animal):
    def speak(self):
        print("Dog barks")
```

---

### 22. What is encapsulation?

**Description:**  
Hiding internal details of objects.

**Answer:**  
Achieved using private variables.

**Code Example:**
```python
class Car:
    def __init__(self):
        self.__speed = 0
```

---

### 23. What is abstraction?

**Description:**  
Hiding complex implementation details.

**Answer:**  
Exposes only necessary features.

**Code Example:**
```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
```

---

### 24. What is the difference between `append()` and `extend()`?

**Description:**  
`append()` adds a single item, `extend()` adds multiple items.

**Answer:**  
`extend()` merges another iterable.

**Code Example:**
```python
lst = [1, 2]
lst.append([3, 4])
lst.extend([5, 6])
```

---

### 25. What is a decorator?

**Description:**  
A function that modifies another function.

**Answer:**  
Used for logging, authentication, etc.

**Code Example:**
```python
def my_decorator(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper

@my_decorator
def say_hello():
    print("Hello")
```

---

### 26. What is `self` in a class?

**Description:**  
Refers to the instance of the class.

**Answer:**  
Used to access instance variables and methods.

**Code Example:**
```python
class Example:
    def show(self):
        print(self)
```

---

### 27. What is the difference between `range()` and `xrange()`?

**Description:**  
`xrange()` is used in Python 2, `range()` in Python 3.

**Answer:**  
`range()` returns a range object in Python 3.

**Code Example:**
```python
for i in range(5):
    print(i)
```

---

### 28. What is a generator?

**Description:**  
A function that yields values one at a time.

**Answer:**  
Uses `yield` keyword.

**Code Example:**
```python
def gen():
    yield 1
    yield 2
```

---

### 29. What is the difference between `yield` and `return`?

**Description:**  
`yield` returns a value and suspends function state.

**Answer:**  
`return` exits the function.

**Code Example:**
```python
def numbers():
    for i in range(3):
        yield i
```

---

### 30. What is a docstring?

**Description:**  
A string literal for documentation.

**Answer:**  
Placed as the first statement in a module, function, class, or method.

**Code Example:**
```python
def foo():
    """This is a docstring."""
    pass
```

---

### 31. How do you read a file in Python?

**Description:**  
Use the `open()` function.

**Answer:**  
Read using `read()` or `readlines()`.

**Code Example:**
```python
with open('file.txt', 'r') as f:
    content = f.read()
```

---

### 32. How do you write to a file?

**Description:**  
Open file in write mode.

**Answer:**  
Use `write()` method.

**Code Example:**
```python
with open('file.txt', 'w') as f:
    f.write("Hello")
```

---

### 33. What is the difference between `read()` and `readline()`?

**Description:**  
`read()` reads entire file, `readline()` reads one line.

**Answer:**  
`readlines()` returns a list of lines.

**Code Example:**
```python
with open('file.txt') as f:
    line = f.readline()
```

---

### 34. What is the purpose of `__init__.py`?

**Description:**  
Marks a directory as a Python package.

**Answer:**  
Can execute initialization code.

**Code Example:**
```python
# __init__.py
```

---

### 35. What is the difference between local and global variables?

**Description:**  
Local variables are defined inside functions.

**Answer:**  
Global variables are defined outside functions.

**Code Example:**
```python
x = 10  # global

def foo():
    y = 5  # local
```

---

### 36. How do you make a variable global inside a function?

**Description:**  
Use the `global` keyword.

**Answer:**  
Allows modification of global variable.

**Code Example:**
```python
x = 1
def change():
    global x
    x = 2
```

---

### 37. What is recursion?

**Description:**  
A function calling itself.

**Answer:**  
Used for problems that can be broken into similar subproblems.

**Code Example:**
```python
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)
```

---

### 38. What is the difference between shallow and deep copy?

**Description:**  
Shallow copy copies references, deep copy copies objects.

**Answer:**  
Use `copy` and `deepcopy` from `copy` module.

**Code Example:**
```python
import copy
lst = [1, [2, 3]]
shallow = copy.copy(lst)
deep = copy.deepcopy(lst)
```

---

### 39. What is the use of `pass` statement?

**Description:**  
A null operation.

**Answer:**  
Used as a placeholder.

**Code Example:**
```python
def foo():
    pass
```

---

### 40. What is the use of `continue` statement?

**Description:**  
Skips the current iteration.

**Answer:**  
Used in loops.

**Code Example:**
```python
for i in range(5):
    if i == 2:
        continue
    print(i)
```

---

### 41. What is the use of `break` statement?

**Description:**  
Exits the loop.

**Answer:**  
Used in loops.

**Code Example:**
```python
for i in range(5):
    if i == 2:
        break
    print(i)
```

---

### 42. What is the difference between `for` and `while` loops?

**Description:**  
`for` loops iterate over sequences, `while` loops run until condition is false.

**Answer:**  
Use `for` for known iterations, `while` for unknown.

**Code Example:**
```python
for i in range(3):
    print(i)

i = 0
while i < 3:
    print(i)
    i += 1
```

---

### 43. What is the purpose of `enumerate()`?

**Description:**  
Returns index and value from an iterable.

**Answer:**  
Useful for loops.

**Code Example:**
```python
for idx, val in enumerate(['a', 'b']):
    print(idx, val)
```

---

### 44. What is the purpose of `zip()`?

**Description:**  
Combines multiple iterables.

**Answer:**  
Returns tuples of corresponding elements.

**Code Example:**
```python
a = [1, 2]
b = ['x', 'y']
for pair in zip(a, b):
    print(pair)
```

---

### 45. What is the difference between `remove()` and `pop()` in lists?

**Description:**  
`remove()` deletes by value, `pop()` by index.

**Answer:**  
`pop()` returns the removed item.

**Code Example:**
```python
lst = [1, 2, 3]
lst.remove(2)
lst.pop(0)
```

---

### 46. What is the use of `del` statement?

**Description:**  
Deletes objects.

**Answer:**  
Can delete variables, list items, etc.

**Code Example:**
```python
x = 10
del x
```

---

### 47. What is the difference between `sort()` and `sorted()`?

**Description:**  
`sort()` sorts in place, `sorted()` returns a new list.

**Answer:**  
Both can take a key function.

**Code Example:**
```python
lst = [3, 1, 2]
lst.sort()
new_lst = sorted(lst)
```

---

### 48. What is a virtual environment?

**Description:**  
Isolated Python environment.

**Answer:**  
Used to manage dependencies.

**Code Example:**
```bash
python -m venv myenv
```

---

### 49. How do you install packages in Python?

**Description:**  
Use `pip` package manager.

**Answer:**  
Install with `pip install package`.

**Code Example:**
```bash
pip install requests
```

---

### 50. What is the use of `__name__ == "__main__"`?

**Description:**  
Checks if script is run directly.

**Answer:**  
Allows code to run only when executed as main program.

**Code Example:**
```python
if __name__ == "__main__":
    print("Run directly")
```

---

### 51. What is the difference between `input()` and `raw_input()`?

**Description:**  
`raw_input()` is in Python 2, `input()` in Python 3.

**Answer:**  
`input()` reads a string from user.

**Code Example:**
```python
name = input("Enter your name: ")
```

---

### 52. What is the use of `assert` statement?

**Description:**  
Checks if condition is true.

**Answer:**  
Raises AssertionError if false.

**Code Example:**
```python
assert 2 + 2 == 4
```

---

### 53. What is the difference between `@staticmethod` and `@classmethod`?

**Description:**  
`staticmethod` doesn't access class or instance, `classmethod` accesses class.

**Answer:**  
`classmethod` receives class as first argument.

**Code Example:**
```python
class MyClass:
    @staticmethod
    def foo():
        pass

    @classmethod
    def bar(cls):
        pass
```

---

### 54. What is the use of `super()`?

**Description:**  
Calls parent class methods.

**Answer:**  
Used in inheritance.

**Code Example:**
```python
class Base:
    def greet(self):
        print("Hello")

class Derived(Base):
    def greet(self):
        super().greet()
        print("Hi")
```

---

### 55. What is the difference between `__str__` and `__repr__`?

**Description:**  
`__str__` is for readable string, `__repr__` for unambiguous representation.

**Answer:**  
`__repr__` is used by `repr()`, `__str__` by `str()`.

**Code Example:**
```python
class Foo:
    def __str__(self):
        return "Foo as string"
    def __repr__(self):
        return "Foo()"
```

---

### 56. What is the use of `property` decorator?

**Description:**  
Defines getter/setter methods.

**Answer:**  
Allows attribute access for methods.

**Code Example:**
```python
class Person:
    def __init__(self, age):
        self._age = age

    @property
    def age(self):
        return self._age
```

---

### 57. What is the difference between mutable and immutable types?

**Description:**  
Mutable types can change, immutable cannot.

**Answer:**  
Lists are mutable, tuples are immutable.

**Code Example:**
```python
lst = [1, 2]
lst[0] = 3  # mutable

tup = (1, 2)
# tup[0] = 3  # error
```

---

### 58. What is the use of `map()` function?

**Description:**  
Applies a function to all items in an iterable.

**Answer:**  
Returns a map object.

**Code Example:**
```python
result = map(str, [1, 2, 3])
print(list(result))
```

---

### 59. What is the use of `filter()` function?

**Description:**  
Filters items based on a function.

**Answer:**  
Returns items where function returns True.

**Code Example:**
```python
result = filter(lambda x: x > 1, [1, 2, 3])
print(list(result))
```

---

### 60. What is the use of `reduce()` function?

**Description:**  
Reduces iterable to a single value.

**Answer:**  
Available in `functools` module.

**Code Example:**
```python
from functools import reduce
result = reduce(lambda x, y: x + y, [1, 2, 3])
```

---

### 61. What is the use of `any()` and `all()`?

**Description:**  
`any()` returns True if any item is True, `all()` if all are True.

**Answer:**  
Used for boolean checks.

**Code Example:**
```python
print(any([0, 1, 0]))
print(all([1, 2, 3]))
```

---

### 62. What is the use of `open()` function?

**Description:**  
Opens a file.

**Answer:**  
Returns a file object.

**Code Example:**
```python
f = open('file.txt', 'r')
```

---

### 63. What is the use of `with` statement?

**Description:**  
Context manager for resources.

**Answer:**  
Automatically handles setup and cleanup.

**Code Example:**
```python
with open('file.txt') as f:
    data = f.read()
```

---

### 64. What is the use of `os` module?

**Description:**  
Interacts with operating system.

**Answer:**  
Provides functions for file and directory operations.

**Code Example:**
```python
import os
print(os.getcwd())
```

---

### 65. What is the use of `sys` module?

**Description:**  
Accesses system-specific parameters.

**Answer:**  
Handles command-line arguments.

**Code Example:**
```python
import sys
print(sys.argv)
```

---

### 66. What is the use of `random` module?

**Description:**  
Generates random numbers.

**Answer:**  
Provides functions for randomization.

**Code Example:**
```python
import random
print(random.randint(1, 10))
```

---

### 67. What is the use of `math` module?

**Description:**  
Provides mathematical functions.

**Answer:**  
Includes trigonometry, logarithms, etc.

**Code Example:**
```python
import math
print(math.sqrt(16))
```

---

### 68. What is the use of `datetime` module?

**Description:**  
Handles dates and times.

**Answer:**  
Provides classes for date/time manipulation.

**Code Example:**
```python
from datetime import datetime
print(datetime.now())
```

---

### 69. What is the use of `json` module?

**Description:**  
Handles JSON data.

**Answer:**  
Serializes and deserializes JSON.

**Code Example:**
```python
import json
data = json.dumps({'a': 1})
```

---

### 70. What is the use of `re` module?

**Description:**  
Handles regular expressions.

**Answer:**  
Provides pattern matching.

**Code Example:**
```python
import re
print(re.match(r'\d+', '123abc'))
```

---

### 71. What is the use of `collections` module?

**Description:**  
Provides specialized container datatypes.

**Answer:**  
Includes namedtuple, deque, Counter, etc.

**Code Example:**
```python
from collections import Counter
print(Counter('aabbc'))
```

---

### 72. What is the use of `itertools` module?

**Description:**  
Provides iterator building blocks.

**Answer:**  
Includes functions for efficient looping.

**Code Example:**
```python
import itertools
for i in itertools.count(1):
    if i > 3:
        break
    print(i)
```

---

### 73. What is the use of `functools` module?

**Description:**  
Provides higher-order functions.

**Answer:**  
Includes `reduce`, `partial`, etc.

**Code Example:**
```python
from functools import partial
def power(base, exp):
    return base ** exp
square = partial(power, exp=2)
```

---

### 74. What is the use of `lambda` functions?

**Description:**  
Creates small anonymous functions.

**Answer:**  
Used for short, throwaway functions.

**Code Example:**
```python
f = lambda x: x + 1
```

---

### 75. What is the use of `try-except-finally`?

**Description:**  
Handles exceptions and cleanup.

**Answer:**  
`finally` always executes.

**Code Example:**
```python
try:
    x = 1 / 0
except ZeroDivisionError:
    print("Error")
finally:
    print("Cleanup")
```

---

### 76. What is the use of `raise` statement?

**Description:**  
Raises an exception.

**Answer:**  
Used to trigger errors.

**Code Example:**
```python
raise ValueError("Invalid value")
```

---

### 77. What is the use of `assert` statement?

**Description:**  
Checks if condition is true.

**Answer:**  
Raises AssertionError if false.

**Code Example:**
```python
assert 2 + 2 == 4
```

---

### 78. What is the use of `isinstance()`?

**Description:**  
Checks object type.

**Answer:**  
Returns True if object is instance of class.

**Code Example:**
```python
print(isinstance(5, int))
```

---

### 79. What is the use of `issubclass()`?

**Description:**  
Checks class inheritance.

**Answer:**  
Returns True if class is subclass.

**Code Example:**
```python
class A: pass
class B(A): pass
print(issubclass(B, A))
```

---

### 80. What is the use of `dir()` function?

**Description:**  
Lists attributes of object.

**Answer:**  
Useful for introspection.

**Code Example:**
```python
print(dir(str))
```

---

### 81. What is the use of `help()` function?

**Description:**  
Displays documentation.

**Answer:**  
Shows docstrings and usage.

**Code Example:**
```python
help(str)
```

---

### 82. What is the use of `id()` function?

**Description:**  
Returns object's memory address.

**Answer:**  
Useful for checking identity.

**Code Example:**
```python
x = 10
print(id(x))
```

---

### 83. What is the use of `type()` function?

**Description:**  
Returns object's type.

**Answer:**  
Used for type checking.

**Code Example:**
```python
print(type(5))
```

---

### 84. What is the use of `globals()` and `locals()`?

**Description:**  
Returns global and local symbol tables.

**Answer:**  
Useful for introspection.

**Code Example:**
```python
print(globals())
print(locals())
```

---

### 85. What is the use of `eval()` function?

**Description:**  
Evaluates a string as Python expression.

**Answer:**  
Use with caution.

**Code Example:**
```python
x = eval('2 + 2')
```

---

### 86. What is the use of `exec()` function?

**Description:**  
Executes Python code from string.

**Answer:**  
Use with caution.

**Code Example:**
```python
exec('print("Hello")')
```

---

### 87. What is the use of `format()` method?

**Description:**  
Formats strings.

**Answer:**  
Supports positional and named arguments.

**Code Example:**
```python
print("Hello, {}".format("World"))
```

---

### 88. What is the use of f-strings?

**Description:**  
String interpolation in Python 3.6+.

**Answer:**  
Embed expressions inside strings.

**Code Example:**
```python
name = "Alice"
print(f"Hello, {name}")
```

---

### 89. What is the use of `join()` method?

**Description:**  
Concatenates iterable of strings.

**Answer:**  
Returns a single string.

**Code Example:**
```python
print(','.join(['a', 'b', 'c']))
```

---

### 90. What is the use of `split()` method?

**Description:**  
Splits string into list.

**Answer:**  
Uses delimiter.

**Code Example:**
```python
print("a,b,c".split(','))
```

---

### 91. What is the use of `strip()` method?

**Description:**  
Removes whitespace from ends.

**Answer:**  
Returns trimmed string.

**Code Example:**
```python
print("  hello  ".strip())
```

---

### 92. What is the use of `replace()` method?

**Description:**  
Replaces substring.

**Answer:**  
Returns new string.

**Code Example:**
```python
print("hello".replace('l', 'x'))
```

---

### 93. What is the use of `find()` method?

**Description:**  
Finds substring position.

**Answer:**  
Returns index or -1.

**Code Example:**
```python
print("hello".find('e'))
```

---

### 94. What is the use of `count()` method?

**Description:**  
Counts occurrences of substring.

**Answer:**  
Returns integer.

**Code Example:**
```python
print("hello".count('l'))
```

---

### 95. What is the use of `upper()` and `lower()` methods?

**Description:**  
Converts case.

**Answer:**  
Returns new string.

**Code Example:**
```python
print("hello".upper())
print("HELLO".lower())
```

---

### 96. What is the use of `startswith()` and `endswith()`?

**Description:**  
Checks string prefix/suffix.

**Answer:**  
Returns boolean.

**Code Example:**
```python
print("hello".startswith('he'))
print("hello".endswith('lo'))
```

---

### 97. What is the use of `len()` function?

**Description:**  
Returns length of object.

**Answer:**  
Works on strings, lists, etc.

**Code Example:**
```python
print(len([1, 2, 3]))
```

---

### 98. What is the use of `min()` and `max()` functions?

**Description:**  
Returns smallest/largest item.

**Answer:**  
Works on iterables.

**Code Example:**
```python
print(min([1, 2, 3]))
print(max([1, 2, 3]))
```

---

### 99. What is the use of `sum()` function?

**Description:**  
Returns sum of items.

**Answer:**  
Works on numbers.

**Code Example:**
```python
print(sum([1, 2, 3]))
```

---

### 100. What is the use of `abs()` function?

**Description:**  
Returns absolute value.

**Answer:**  
Works on numbers.

**Code Example:**
```python
print(abs(-5))
```

---
### 101. What is the use of `round()` function?

**Description:**  
Rounds a number to specified decimals.

**Answer:**  
Returns rounded value.

**Code Example:**
```python
print(round(3.14159, 2))
```

---

### 102. What is the use of `divmod()` function?

**Description:**  
Returns quotient and remainder.

**Answer:**  
Useful for division operations.

**Code Example:**
```python
print(divmod(7, 3))
```

---

### 103. What is the use of `enumerate()` function?

**Description:**  
Returns index and value from iterable.

**Answer:**  
Useful for loops.

**Code Example:**
```python
for i, v in enumerate(['a', 'b']):
    print(i, v)
```

---

### 104. What is the use of `sorted()` function?

**Description:**  
Returns a sorted list.

**Answer:**  
Does not modify original iterable.

**Code Example:**
```python
print(sorted([3, 1, 2]))
```

---

### 105. What is the use of `reversed()` function?

**Description:**  
Returns reversed iterator.

**Answer:**  
Does not modify original iterable.

**Code Example:**
```python
print(list(reversed([1, 2, 3])))
```

---

### 106. What is the use of `zip()` function?

**Description:**  
Combines multiple iterables.

**Answer:**  
Returns tuples of corresponding elements.

**Code Example:**
```python
a = [1, 2]
b = [3, 4]
print(list(zip(a, b)))
```

---

### 107. What is the use of `all()` function?

**Description:**  
Returns True if all elements are true.

**Answer:**  
Useful for boolean checks.

**Code Example:**
```python
print(all([True, True, False]))
```

---

### 108. What is the use of `any()` function?

**Description:**  
Returns True if any element is true.

**Answer:**  
Useful for boolean checks.

**Code Example:**
```python
print(any([False, True, False]))
```

---

### 109. What is the use of `chr()` and `ord()` functions?

**Description:**  
`chr()` converts integer to character, `ord()` vice versa.

**Answer:**  
Used for ASCII/unicode conversions.

**Code Example:**
```python
print(chr(65))
print(ord('A'))
```

---

### 110. What is the use of `bin()`, `oct()`, and `hex()` functions?

**Description:**  
Convert integers to binary, octal, and hexadecimal strings.

**Answer:**  
Useful for number base conversions.

**Code Example:**
```python
print(bin(10))
print(oct(10))
print(hex(10))
```

---

### 111. What is the use of `is` operator?

**Description:**  
Checks object identity.

**Answer:**  
Returns True if objects are same.

**Code Example:**
```python
a = [1]
b = a
print(a is b)
```

---

### 112. What is the use of `==` operator?

**Description:**  
Checks value equality.

**Answer:**  
Returns True if values are equal.

**Code Example:**
```python
a = [1]
b = [1]
print(a == b)
```

---

### 113. What is the use of `not`, `and`, `or` operators?

**Description:**  
Logical operators.

**Answer:**  
Used for boolean logic.

**Code Example:**
```python
print(not False)
print(True and False)
print(True or False)
```

---

### 114. What is the use of `in` and `not in` operators?

**Description:**  
Membership operators.

**Answer:**  
Check if value is in iterable.

**Code Example:**
```python
print(1 in [1, 2, 3])
print(4 not in [1, 2, 3])
```

---

### 115. What is the use of `isinstance()` function?

**Description:**  
Checks object type.

**Answer:**  
Returns True if object is instance of class.

**Code Example:**
```python
print(isinstance(5, int))
```

---

### 116. What is the use of `issubclass()` function?

**Description:**  
Checks class inheritance.

**Answer:**  
Returns True if class is subclass.

**Code Example:**
```python
class A: pass
class B(A): pass
print(issubclass(B, A))
```

---

### 117. What is the use of `del` statement?

**Description:**  
Deletes objects.

**Answer:**  
Can delete variables, list items, etc.

**Code Example:**
```python
x = 10
del x
```

---

### 118. What is the use of `global` keyword?

**Description:**  
Declares global variable inside function.

**Answer:**  
Allows modification of global variable.

**Code Example:**
```python
x = 1
def foo():
    global x
    x = 2
```

---

### 119. What is the use of `nonlocal` keyword?

**Description:**  
Declares nonlocal variable in nested function.

**Answer:**  
Allows modification of enclosing scope variable.

**Code Example:**
```python
def outer():
    x = 1
    def inner():
        nonlocal x
        x = 2
    inner()
    print(x)
```

---

### 120. What is the use of `yield` keyword?

**Description:**  
Creates generator.

**Answer:**  
Yields value and suspends function state.

**Code Example:**
```python
def gen():
    yield 1
    yield 2
```

---

### 121. What is the use of `return` statement?

**Description:**  
Exits function and returns value.

**Answer:**  
Ends function execution.

**Code Example:**
```python
def foo():
    return 42
```

---

### 122. What is the use of `break` statement?

**Description:**  
Exits loop.

**Answer:**  
Used in loops.

**Code Example:**
```python
for i in range(5):
    if i == 2:
        break
```

---

### 123. What is the use of `continue` statement?

**Description:**  
Skips current iteration.

**Answer:**  
Used in loops.

**Code Example:**
```python
for i in range(5):
    if i == 2:
        continue
    print(i)
```

---

### 124. What is the use of `pass` statement?

**Description:**  
Null operation.

**Answer:**  
Used as placeholder.

**Code Example:**
```python
def foo():
    pass
```

---

### 125. What is the use of `assert` statement?

**Description:**  
Checks if condition is true.

**Answer:**  
Raises AssertionError if false.

**Code Example:**
```python
assert 2 + 2 == 4
```

---

### 126. What is the use of `raise` statement?

**Description:**  
Raises exception.

**Answer:**  
Used to trigger errors.

**Code Example:**
```python
raise ValueError("Error")
```

---

### 127. What is the use of `try-except` block?

**Description:**  
Handles exceptions.

**Answer:**  
Catches and handles errors.

**Code Example:**
```python
try:
    x = 1 / 0
except ZeroDivisionError:
    print("Error")
```

---

### 128. What is the use of `finally` block?

**Description:**  
Executes code regardless of exception.

**Answer:**  
Used for cleanup.

**Code Example:**
```python
try:
    x = 1 / 0
except ZeroDivisionError:
    print("Error")
finally:
    print("Cleanup")
```

---

### 129. What is the use of `else` in exception handling?

**Description:**  
Executes if no exception occurs.

**Answer:**  
Used after `try-except`.

**Code Example:**
```python
try:
    x = 1
except:
    print("Error")
else:
    print("No error")
```

---

### 130. What is the use of `with` statement?

**Description:**  
Context manager for resources.

**Answer:**  
Handles setup and cleanup.

**Code Example:**
```python
with open('file.txt') as f:
    data = f.read()
```

---

### 131. What is a context manager?

**Description:**  
Manages resources with `with` statement.

**Answer:**  
Defines `__enter__` and `__exit__` methods.

**Code Example:**
```python
class MyManager:
    def __enter__(self):
        print("Enter")
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Exit")
```

---

### 132. What is a package in Python?

**Description:**  
Collection of modules.

**Answer:**  
Organizes code into directories.

**Code Example:**
```python
# directory with __init__.py is a package
```

---

### 133. What is pip?

**Description:**  
Python package manager.

**Answer:**  
Installs and manages packages.

**Code Example:**
```bash
pip install numpy
```

---

### 134. What is virtualenv?

**Description:**  
Creates isolated Python environments.

**Answer:**  
Manages dependencies per project.

**Code Example:**
```bash
python -m venv myenv
```

---

### 135. What is conda?

**Description:**  
Package and environment manager.

**Answer:**  
Used for Python and other languages.

**Code Example:**
```bash
conda create -n myenv python=3.8
```

---

### 136. What is the use of requirements.txt?

**Description:**  
Lists project dependencies.

**Answer:**  
Used by pip to install packages.

**Code Example:**
```bash
pip install -r requirements.txt
```

---

### 137. What is the use of setup.py?

**Description:**  
Build script for Python packages.

**Answer:**  
Defines package metadata.

**Code Example:**
```python
from setuptools import setup
setup(name='mypackage')
```

---

### 138. What is unittest?

**Description:**  
Python's built-in testing framework.

**Answer:**  
Used for unit testing.

**Code Example:**
```python
import unittest
class Test(unittest.TestCase):
    def test_add(self):
        self.assertEqual(1 + 1, 2)
```

---

### 139. What is pytest?

**Description:**  
Third-party testing framework.

**Answer:**  
Simplifies writing tests.

**Code Example:**
```python
def test_add():
    assert 1 + 1 == 2
```

---

### 140. What is doctest?

**Description:**  
Tests embedded in docstrings.

**Answer:**  
Validates code examples.

**Code Example:**
```python
def add(a, b):
    """
    >>> add(2, 3)
    5
    """
    return a + b
```

---

### 141. What is the use of logging module?

**Description:**  
Provides logging facility.

**Answer:**  
Records messages for debugging.

**Code Example:**
```python
import logging
logging.info("Info message")
```

---

### 142. What is the use of argparse module?

**Description:**  
Parses command-line arguments.

**Answer:**  
Builds CLI interfaces.

**Code Example:**
```python
import argparse
parser = argparse.ArgumentParser()
parser.add_argument('--foo')
```

---

### 143. What is the use of sys.argv?

**Description:**  
List of command-line arguments.

**Answer:**  
Accesses script arguments.

**Code Example:**
```python
import sys
print(sys.argv)
```

---

### 144. What is the use of os.environ?

**Description:**  
Accesses environment variables.

**Answer:**  
Reads and sets variables.

**Code Example:**
```python
import os
print(os.environ.get('HOME'))
```

---

### 145. What is the use of os.path?

**Description:**  
Handles file paths.

**Answer:**  
Joins, splits, and checks paths.

**Code Example:**
```python
import os
print(os.path.join('a', 'b'))
```

---

### 146. What is the use of shutil module?

**Description:**  
High-level file operations.

**Answer:**  
Copies, moves, deletes files.

**Code Example:**
```python
import shutil
shutil.copy('a.txt', 'b.txt')
```

---

### 147. What is the use of glob module?

**Description:**  
Finds files by pattern.

**Answer:**  
Returns list of matching files.

**Code Example:**
```python
import glob
print(glob.glob('*.py'))
```

---

### 148. What is the use of subprocess module?

**Description:**  
Runs external commands.

**Answer:**  
Spawns new processes.

**Code Example:**
```python
import subprocess
subprocess.run(['echo', 'Hello'])
```

---

### 149. What is the use of threading module?

**Description:**  
Runs code in parallel threads.

**Answer:**  
Enables concurrency.

**Code Example:**
```python
import threading
def worker():
    print("Worker")
t = threading.Thread(target=worker)
t.start()
```

---

### 150. What is the use of multiprocessing module?

**Description:**  
Runs code in parallel processes.

**Answer:**  
Enables true parallelism.

**Code Example:**
```python
import multiprocessing
def worker():
    print("Worker")
p = multiprocessing.Process(target=worker)
p.start()
```

---

### 151. What is GIL in Python?

**Description:**  
Global Interpreter Lock.

**Answer:**  
Prevents true parallel threads.

**Code Example:**
```python
# GIL is internal to CPython
```

---

### 152. What is the use of asyncio module?

**Description:**  
Supports asynchronous programming.

**Answer:**  
Handles async I/O.

**Code Example:**
```python
import asyncio
async def main():
    print("Hello")
asyncio.run(main())
```

---

### 153. What is an iterator?

**Description:**  
Object that returns items one at a time.

**Answer:**  
Implements `__iter__` and `__next__`.

**Code Example:**
```python
it = iter([1, 2, 3])
print(next(it))
```

---

### 154. What is an iterable?

**Description:**  
Object that can be looped over.

**Answer:**  
Implements `__iter__`.

**Code Example:**
```python
lst = [1, 2, 3]
for x in lst:
    print(x)
```

---

### 155. What is the use of generator expression?

**Description:**  
Creates generator using parentheses.

**Answer:**  
Efficient memory usage.

**Code Example:**
```python
gen = (x*x for x in range(5))
```

---

### 156. What is the use of list comprehension?

**Description:**  
Creates list using brackets.

**Answer:**  
Concise syntax.

**Code Example:**
```python
lst = [x*x for x in range(5)]
```

---

### 157. What is the use of set comprehension?

**Description:**  
Creates set using braces.

**Answer:**  
Concise syntax.

**Code Example:**
```python
s = {x*x for x in range(5)}
```

---

### 158. What is the use of dict comprehension?

**Description:**  
Creates dictionary using braces.

**Answer:**  
Concise syntax.

**Code Example:**
```python
d = {x: x*x for x in range(5)}
```

---

### 159. What is the use of namedtuple?

**Description:**  
Tuple with named fields.

**Answer:**  
Improves readability.

**Code Example:**
```python
from collections import namedtuple
Point = namedtuple('Point', 'x y')
p = Point(1, 2)
```

---

### 160. What is the use of deque?

**Description:**  
Double-ended queue.

**Answer:**  
Efficient appends and pops.

**Code Example:**
```python
from collections import deque
d = deque([1, 2, 3])
d.appendleft(0)
```

---

### 161. What is the use of Counter?

**Description:**  
Counts hashable objects.

**Answer:**  
Returns dictionary of counts.

**Code Example:**
```python
from collections import Counter
c = Counter('aabbc')
```

---

### 162. What is the use of defaultdict?

**Description:**  
Dictionary with default values.

**Answer:**  
Avoids KeyError.

**Code Example:**
```python
from collections import defaultdict
d = defaultdict(int)
d['a'] += 1
```

---

### 163. What is the use of OrderedDict?

**Description:**  
Dictionary that remembers order.

**Answer:**  
Preserves insertion order.

**Code Example:**
```python
from collections import OrderedDict
od = OrderedDict()
od['a'] = 1
```

---

### 164. What is the use of heapq module?

**Description:**  
Implements heap queue.

**Answer:**  
Efficient priority queue.

**Code Example:**
```python
import heapq
heap = [3, 1, 2]
heapq.heapify(heap)
```

---

### 165. What is the use of bisect module?

**Description:**  
Binary search for lists.

**Answer:**  
Finds insertion point.

**Code Example:**
```python
import bisect
lst = [1, 2, 4]
print(bisect.bisect(lst, 3))
```

---

### 166. What is the use of array module?

**Description:**  
Efficient arrays of basic values.

**Answer:**  
Less memory than lists.

**Code Example:**
```python
import array
a = array.array('i', [1, 2, 3])
```

---

### 167. What is the use of struct module?

**Description:**  
Handles binary data.

**Answer:**  
Packs and unpacks bytes.

**Code Example:**
```python
import struct
b = struct.pack('i', 123)
```

---

### 168. What is the use of pickle module?

**Description:**  
Serializes Python objects.

**Answer:**  
Saves and loads objects.

**Code Example:**
```python
import pickle
data = pickle.dumps([1, 2, 3])
```

---

### 169. What is the use of shelve module?

**Description:**  
Persistent dictionary-like object.

**Answer:**  
Stores objects in file.

**Code Example:**
```python
import shelve
with shelve.open('data') as db:
    db['key'] = [1, 2, 3]
```

---

### 170. What is the use of csv module?

**Description:**  
Reads and writes CSV files.

**Answer:**  
Handles comma-separated values.

**Code Example:**
```python
import csv
with open('data.csv') as f:
    reader = csv.reader(f)
```

---

### 171. What is the use of xml.etree.ElementTree?

**Description:**  
Parses and creates XML.

**Answer:**  
Handles XML data.

**Code Example:**
```python
import xml.etree.ElementTree as ET
tree = ET.parse('data.xml')
```

---

### 172. What is the use of urllib module?

**Description:**  
Handles URLs.

**Answer:**  
Opens and reads URLs.

**Code Example:**
```python
import urllib.request
response = urllib.request.urlopen('http://example.com')
```

---

### 173. What is the use of requests library?

**Description:**  
Simplifies HTTP requests.

**Answer:**  
Handles web APIs.

**Code Example:**
```python
import requests
r = requests.get('http://example.com')
```

---

### 174. What is the use of BeautifulSoup?

**Description:**  
Parses HTML and XML.

**Answer:**  
Extracts data from web pages.

**Code Example:**
```python
from bs4 import BeautifulSoup
soup = BeautifulSoup('<html></html>', 'html.parser')
```

---

### 175. What is the use of pandas library?

**Description:**  
Data analysis and manipulation.

**Answer:**  
Handles tabular data.

**Code Example:**
```python
import pandas as pd
df = pd.DataFrame({'a': [1, 2]})
```

---

### 176. What is the use of numpy library?

**Description:**  
Numerical computing.

**Answer:**  
Efficient arrays and math functions.

**Code Example:**
```python
import numpy as np
arr = np.array([1, 2, 3])
```

---

### 177. What is the use of matplotlib library?

**Description:**  
Data visualization.

**Answer:**  
Creates plots and charts.

**Code Example:**
```python
import matplotlib.pyplot as plt
plt.plot([1, 2, 3])
plt.show()
```

---

### 178. What is the use of seaborn library?

**Description:**  
Statistical data visualization.

**Answer:**  
Built on matplotlib.

**Code Example:**
```python
import seaborn as sns
sns.lineplot(x=[1,2], y=[3,4])
```

---

### 179. What is the use of scikit-learn?

**Description:**  
Machine learning library.

**Answer:**  
Provides algorithms and tools.

**Code Example:**
```python
from sklearn.linear_model import LinearRegression
model = LinearRegression()
```

---

### 180. What is the use of tensorflow?

**Description:**  
Deep learning library.

**Answer:**  
Builds neural networks.

**Code Example:**
```python
import tensorflow as tf
x = tf.constant([1, 2, 3])
```

---

### 181. What is the use of flask?

**Description:**  
Web framework.

**Answer:**  
Builds web applications.

**Code Example:**
```python
from flask import Flask
app = Flask(__name__)
```

---

### 182. What is the use of django?

**Description:**  
High-level web framework.

**Answer:**  
Builds robust web apps.

**Code Example:**
```python
# django-admin startproject mysite
```

---

### 183. What is the use of sqlalchemy?

**Description:**  
Database toolkit.

**Answer:**  
ORM for databases.

**Code Example:**
```python
from sqlalchemy import create_engine
engine = create_engine('sqlite:///:memory:')
```

---

### 184. What is the use of pytest fixtures?

**Description:**  
Setup and teardown for tests.

**Answer:**  
Reusable test resources.

**Code Example:**
```python
import pytest
@pytest.fixture
def data():
    return [1, 2, 3]
```

---

### 185. What is the use of mock in testing?

**Description:**  
Simulates objects in tests.

**Answer:**  
Replaces dependencies.

**Code Example:**
```python
from unittest.mock import Mock
m = Mock()
```

---

### 186. What is the use of coverage.py?

**Description:**  
Measures test coverage.

**Answer:**  
Shows untested code.

**Code Example:**
```bash
coverage run -m pytest
coverage report
```

---

### 187. What is the use of tox?

**Description:**  
Automates testing in multiple environments.

**Answer:**  
Checks compatibility.

**Code Example:**
```bash
tox
```

---

### 188. What is the use of Sphinx?

**Description:**  
Generates documentation.

**Answer:**  
Builds docs from code.

**Code Example:**
```bash
sphinx-quickstart
```

---

### 189. What is the use of pylint?

**Description:**  
Checks code quality.

**Answer:**  
Finds errors and style issues.

**Code Example:**
```bash
pylint myscript.py
```

---

### 190. What is the use of flake8?

**Description:**  
Checks code style.

**Answer:**  
Combines linting tools.

**Code Example:**
```bash
flake8 myscript.py
```

---

### 191. What is the use of black?

**Description:**  
Code formatter.

**Answer:**  
Automatically formats code.

**Code Example:**
```bash
black myscript.py
```

---

### 192. What is the use of isort?

**Description:**  
Sorts imports.

**Answer:**  
Organizes import statements.

**Code Example:**
```bash
isort myscript.py
```

---

### 193. What is the use of mypy?

**Description:**  
Checks type hints.

**Answer:**  
Static type checker.

**Code Example:**
```bash
mypy myscript.py
```

---

### 194. What is the use of typing module?

**Description:**  
Supports type hints.

**Answer:**  
Improves code clarity.

**Code Example:**
```python
from typing import List
def foo(x: List[int]) -> int:
    return sum(x)
```

---

### 195. What is the use of dataclasses?

**Description:**  
Creates classes for storing data.

**Answer:**  
Reduces boilerplate code.

**Code Example:**
```python
from dataclasses import dataclass
@dataclass
class Point:
    x: int
    y: int
```

---

### 196. What is the use of __slots__?

**Description:**  
Restricts attribute creation.

**Answer:**  
Saves memory in classes.

**Code Example:**
```python
class Point:
    __slots__ = ['x', 'y']
```

---

### 197. What is the use of __call__ method?

**Description:**  
Makes object callable.

**Answer:**  
Defines behavior for function call.

**Code Example:**
```python
class Foo:
    def __call__(self):
        print("Called")
```

---

### 198. What is the use of __getitem__ method?

**Description:**  
Defines item access.

**Answer:**  
Implements indexing.

**Code Example:**
```python
class Foo:
    def __getitem__(self, key):
        return key * 2
```

---

### 199. What is the use of __setitem__ method?

**Description:**  
Defines item assignment.

**Answer:**  
Implements indexed assignment.

**Code Example:**
```python
class Foo:
    def __setitem__(self, key, value):
        print(f"Set {key} to {value}")
```

---

### 200. What is the use of __iter__ and __next__ methods?

**Description:**  
Defines iteration protocol.

**Answer:**  
Implements custom iterators.

**Code Example:**
```python
class Counter:
    def __init__(self, n):
        self.n = n
    def __iter__(self):
        return self
    def __next__(self):
        if self.n == 0:
            raise StopIteration
        self.n -= 1
        return self.n
```

---
*Due to space constraints, only the first 100 questions are shown. Please request the next 100 for completion.*
