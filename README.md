# Python Basic Concepts

Below are the fundamental concepts in Python, each with code examples and brief descriptions.

## 1. Variables

Variables store data values. You assign values using the `=` operator.

```python
x = 5
name = "Sunny"
```
*`x` is an integer variable, `name` is a string variable.*

---

## 2. Data Types

Python has several built-in data types.

```python
number = 10        # int: integer
pi = 3.14          # float: floating-point number
is_valid = True    # bool: boolean value
text = "Hello"     # str: string
```
*Each variable holds a different type of data.*

---

## 3. Conditional Statements

Conditional statements control the flow based on conditions.

```python
if x > 0:
    print("Positive")
else:
    print("Non-positive")
```
*Checks if `x` is positive and prints a message accordingly.*

---

## 4. Loops

Loops repeat a block of code multiple times.

```python
for i in range(5):
    print(i)  # Prints numbers 0 to 4

count = 0
while count < 5:
    print(count)
    count += 1  # Prints numbers 0 to 4
```
*`for` loop iterates over a sequence; `while` loop repeats while a condition is true.*

---

## 5. Functions

Functions are reusable blocks of code.

```python
def greet(name):
    print(f"Hello, {name}!")

greet("Sunny")
```
*Defines a function `greet` and calls it with an argument.*

---

## 6. Lists

Lists store multiple items in a single variable.

```python
fruits = ["apple", "banana", "cherry"]
print(fruits[0])  # apple
```
*Access list elements by index.*

---

## 7. Dictionaries

Dictionaries store key-value pairs.

```python
person = {"name": "Sunny", "age": 25}
print(person["name"])  # Sunny
```
*Access values using keys.*

---

## 8. Tuples

Tuples are immutable sequences.

```python
coordinates = (10, 20)
print(coordinates[1])  # 20
```
*Tuples cannot be changed after creation.*

---

## 9. Sets

Sets store unique items.

```python
unique_numbers = {1, 2, 3, 2}
print(unique_numbers)  # {1, 2, 3}
```
*Duplicate values are removed automatically.*

---

## 10. Importing Modules

Modules add extra functionality.

```python
import math
print(math.sqrt(16))  # 4.0
```
*Imports the `math` module and uses its function.*

---

## 11. Exception Handling

Handle errors gracefully using `try` and `except`.

```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")
```
*Catches division by zero errors.*

---

## 12. Classes and Objects

Classes define custom data types.

```python
class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"Hello, {self.name}!")

p = Person("Sunny")
p.greet()
```
*Defines a class and creates an object.*

---

## 13. File Handling

Read and write files.

```python
with open("example.txt", "w") as f:
    f.write("Hello, file!")

with open("example.txt", "r") as f:
    content = f.read()
    print(content)
```
*Writes to and reads from a file.*

---

## 14. List Comprehensions

Concise way to create lists.

```python
squares = [x**2 for x in range(5)]
print(squares)  # [0, 1, 4, 9, 16]
```
*Generates a list of squares.*

---

## 15. Lambda Functions

Small anonymous functions.

```python
add = lambda a, b: a + b
print(add(2, 3))  # 5
```
*Defines a quick function without a name.*

---

## 16. Match Statement

Pattern matching with `match` (Python 3.10+).

```python
value = 2
match value:
    case 1:
        print("One")
    case 2:
        print("Two")
    case _:
        print("Other")
```
*Selects code to run based on the value pattern.*

---

## 17. Arrays

Arrays are available via the `array` module for efficient storage of numeric data.

```python
import array
arr = array.array('i', [1, 2, 3, 4])
print(arr[2])  # 3
```
*Arrays are like lists but store elements of the same type.*

---

## 18. OOP: Inheritance

Inheritance allows a class to use methods and properties of another class.

```python
class Animal:
    def speak(self):
        print("Animal speaks")

class Dog(Animal):
    def speak(self):
        print("Dog barks")

d = Dog()
d.speak()  # Dog barks
```
*`Dog` inherits from `Animal` and overrides the `speak` method.*

---

## 19. Iterators

Iterators allow looping over objects.

```python
numbers = [1, 2, 3]
it = iter(numbers)
print(next(it))  # 1
print(next(it))  # 2
```
*Use `iter()` and `next()` to manually iterate over a sequence.*

---

## 20. Polymorphism

Polymorphism lets different classes use the same interface.

```python
class Cat:
    def speak(self):
        print("Meow")

class Dog:
    def speak(self):
        print("Bark")

def animal_sound(animal):
    animal.speak()

animal_sound(Cat())  # Meow
animal_sound(Dog())  # Bark
```
*Different objects respond to the same method call in their own way.*

---

## 21. Scope

Scope determines where variables are accessible.

```python
def func():
    x = 10  # Local scope
    print(x)

x = 5  # Global scope
func()
print(x)
```
*Variables defined inside functions are local; outside are global.*


---

## 22. Regular Expressions

Regular expressions (`re` module) are used for pattern matching in strings.

```python
import re

pattern = r"cat"
text = "The cat sat on the mat."

match = re.search(pattern, text)
if match:
    print("Found:", match.group())
else:
    print("Not found")
```
*Searches for the word "cat" in the text.*

---

## 23. Try-Except-Finally

`try`, `except`, and `finally` blocks handle exceptions and ensure cleanup.

```python
try:
    x = int("not a number")
except ValueError:
    print("Conversion failed!")
finally:
    print("This always runs.")
```
*Handles conversion errors and always executes the `finally` block.*


## 24. Generators

Generators produce items one at a time using `yield`.

```python
def count_up_to(n):
    count = 1
    while count <= n:
        yield count
        count += 1

for num in count_up_to(3):
    print(num)  # 1, 2, 3
```
*Generators are memory-efficient for large sequences.*

---

## 25. Decorators

Decorators modify the behavior of functions.

```python
def my_decorator(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

say_hello()
```
*Adds extra functionality before and after a function call.*

---

## 26. Context Managers

Context managers handle setup and cleanup actions, often using `with`.

```python
with open("example.txt", "r") as f:
    data = f.read()
    print(data)
```
*Automatically closes the file after use.*

---

## 27. Type Hinting

Type hints specify expected variable and function types.

```python
def add(a: int, b: int) -> int:
    return a + b
```
*Improves code readability and helps with static analysis.*

---

## 28. Docstrings

Docstrings document modules, classes, and functions.

```python
def multiply(a, b):
    """Multiply two numbers and return the result."""
    return a * b
```
*Use triple quotes for documentation.*

---

## 29. Virtual Environments

Virtual environments isolate project dependencies.

```bash
python -m venv myenv
source myenv/bin/activate  # On Unix/macOS
myenv\Scripts\activate     # On Windows
```
*Keeps dependencies separate for each project.*

---

## 30. List, Dict, and Set Methods

Built-in methods for manipulating collections.

```python
numbers = [1, 2, 3]
numbers.append(4)  # [1, 2, 3, 4]

person = {"name": "Sunny"}
person.update({"age": 25})  # {'name': 'Sunny', 'age': 25}

unique = {1, 2}
unique.add(3)  # {1, 2, 3}
```
*Use methods to modify lists, dictionaries, and sets.*

---

## 31. The `__main__` Block

Run code only when the file is executed directly.

```python
if __name__ == "__main__":
    print("This runs when executed directly.")
```
*Prevents code from running on import.*

---

## 32. The `*args` and `**kwargs`

Handle variable numbers of arguments in functions.

```python
def demo(*args, **kwargs):
    print(args)
    print(kwargs)

demo(1, 2, a=3, b=4)

# Output
# (1, 2)
# {'a': 3, 'b': 4}
```


*`*args` collects positional arguments, `**kwargs` collects keyword arguments.*

---

## 33. The `pass` Statement

`pass` is a placeholder for future code.

```python
def empty_function():
    pass
```
*Does nothing; useful for stubs.*

---

## 34. The `assert` Statement

`assert` tests if a condition is true.

```python
x = 5
assert x > 0, "x must be positive"
```
*Raises an error if the condition is false.*

---

## 35. The `global` and `nonlocal` Keywords

Modify variable scope inside functions.

```python
x = 1
def change_global():
    global x
    x = 2

def outer():
    y = 3
    def inner():
        nonlocal y
        y = 4
    inner()
    print(y)  # 4
```
*`global` changes global variables; `nonlocal` changes variables in enclosing scopes.*

## 36. The `enumerate()` Function

`enumerate()` adds a counter to an iterable.

```python
fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits):
    print(index, fruit)
```
*Returns both index and value when looping.*

---

## 37. The `zip()` Function

`zip()` combines multiple iterables element-wise.

```python
names = ["Alice", "Bob"]
scores = [85, 90]
for name, score in zip(names, scores):
    print(name, score)
```
*Pairs elements from each iterable.*

---

## 38. The `map()` and `filter()` Functions

`map()` applies a function to all items; `filter()` selects items by condition.

```python
numbers = [1, 2, 3]
squared = list(map(lambda x: x**2, numbers))  # [1, 4, 9]
evens = list(filter(lambda x: x % 2 == 0, numbers))  # [2]
```
*Transforms or filters collections.*

---

## 39. The `del` Statement

`del` deletes variables or items.

```python
numbers = [1, 2, 3]
del numbers[1]
print(numbers)  # [1, 3]
```
*Removes objects or elements.*

---

## 40. The `is` and `==` Operators

`is` checks identity; `==` checks equality.

```python
a = [1, 2]
b = [1, 2]
print(a == b)  # True
print(a is b)  # False
```
*`is` compares memory addresses; `==` compares values.*

---

## 41. The `slice` Object

`slice` creates custom slices of sequences.

```python
numbers = [0, 1, 2, 3, 4]
s = slice(1, 4)
print(numbers[s])  # [1, 2, 3]
```
*Extracts parts of sequences.*

---

## 42. The `property` Decorator

`property` creates managed attributes in classes.

```python
class Circle:
    def __init__(self, radius):
        self._radius = radius

    @property
    def radius(self):
        return self._radius

c = Circle(5)
print(c.radius)  # 5
```
*Controls access to attributes.*

---

## 43. The `staticmethod` and `classmethod` Decorators

Define methods that don't depend on instance or use the class itself.

```python
class Demo:
    @staticmethod
    def hello():
        print("Hello")

    @classmethod
    def show_class(cls):
        print(cls)

Demo.hello()
Demo.show_class()
```
*`staticmethod` ignores instance/class; `classmethod` uses the class.*

---

## 44. The `__init__`, `__str__`, and Other Dunder Methods

Special methods customize class behavior.

```python
class Book:
    def __init__(self, title):
        self.title = title

    def __str__(self):
        return f"Book: {self.title}"

b = Book("Python")
print(b)  # Book: Python
```
*Dunder methods start and end with double underscores.*

---

## 45. The `with` Statement for Custom Context Managers

Create your own context managers using `__enter__` and `__exit__`.

```python
class MyContext:
    def __enter__(self):
        print("Entering")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Exiting")

with MyContext():
    print("Inside")
```
*Manages resources automatically.*

---

## 46. The `collections` Module

Provides specialized container datatypes.

```python
from collections import Counter

data = ["a", "b", "a"]
counter = Counter(data)
print(counter)  # Counter({'a': 2, 'b': 1})
```
*Useful for counting, grouping, and more.*

---

## 47. The `itertools` Module

Efficient looping and combinatorics tools.

```python
import itertools

for item in itertools.combinations([1, 2, 3], 2):
    print(item)
```
*Generates combinations, permutations, and more.*

---

## 48. The `functools` Module

Higher-order functions and decorators.

```python
from functools import lru_cache

@lru_cache(maxsize=32)
def fib(n):
    if n < 2:
        return n
    return fib(n-1) + fib(n-2)

print(fib(10))
```
*Provides memoization and function tools.*

---

## 49. The `os` and `sys` Modules

Interact with the operating system and Python runtime.

```python
import os
import sys

print(os.getcwd())  # Current directory
print(sys.version)  # Python version
```
*Manage files, directories, and system info.*

---

## 50. The `datetime` Module

Work with dates and times.

```python
from datetime import datetime

now = datetime.now()
print(now.strftime("%Y-%m-%d %H:%M:%S"))
```
*Format and manipulate date/time values.*

---

## 51. The `json` Module

Work with JSON data for serialization and deserialization.

```python
import json

data = {"name": "Sunny", "age": 25}
json_str = json.dumps(data)
print(json_str)  # '{"name": "Sunny", "age": 25}'

parsed = json.loads(json_str)
print(parsed["name"])  # Sunny
```
*Converts between Python objects and JSON strings.*

---

## 52. The `argparse` Module

Parse command-line arguments.

```python
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--name")
args = parser.parse_args()
print(args.name)
```
*Handles command-line options and arguments.*

---

## 53. The `logging` Module

Flexible logging for applications.

```python
import logging

logging.basicConfig(level=logging.INFO)
logging.info("This is an info message")
```
*Records messages for debugging and monitoring.*

---

## 54. The `threading` and `multiprocessing` Modules

Concurrency and parallelism.

```python
import threading

def worker():
    print("Worker running")

t = threading.Thread(target=worker)
t.start()
t.join()
```
*Run code in parallel threads or processes.*

---

## 55. The `asyncio` Module

Asynchronous programming for IO-bound tasks.

```python
import asyncio

async def main():
    print("Hello")
    await asyncio.sleep(1)
    print("World")

asyncio.run(main())
```
*Write concurrent code using async/await.*

---

## 56. The `reversed()` and `sorted()` Functions

Reverse and sort sequences.

```python
numbers = [3, 1, 2]
print(list(reversed(numbers)))  # [2, 1, 3]
print(sorted(numbers))          # [1, 2, 3]
```
*Manipulate sequence order.*

---

## 57. The `super()` Function

Call parent class methods.

```python
class Base:
    def greet(self):
        print("Hello from Base")

class Child(Base):
    def greet(self):
        super().greet()
        print("Hello from Child")

c = Child()
c.greet()
```
*Access superclass methods in subclasses.*

---

## 58. The `__slots__` Attribute

Limit instance attributes for memory optimization.

```python
class Point:
    __slots__ = ['x', 'y']
    def __init__(self, x, y):
        self.x = x
        self.y = y
```
*Reduces memory usage for many objects.*

---

## 59. The `abc` Module (Abstract Base Classes)

Define abstract classes and methods.

```python
from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass
```
*Enforces method implementation in subclasses.*

---

## 60. The `yield from` Statement

Delegate part of a generator to another generator.

```python
def gen():
    yield from range(3)

for i in gen():
    print(i)
```
*Simplifies generator composition.*

---

## 61. The `typing` Module

Advanced type hints for complex data structures.

```python
from typing import List, Dict

def process(data: List[Dict[str, int]]) -> None:
    for item in data:
        print(item)
```
*Supports generic types and type aliases.*

---

## 62. The `dataclasses` Module

Simplifies class creation for storing data.

```python
from dataclasses import dataclass

@dataclass
class User:
    name: str
    age: int

u = User("Sunny", 25)
print(u)
```
*Automatically adds methods like `__init__` and `__repr__`.*

---

## 63. The `match-case` Structural Pattern Matching

Advanced pattern matching (Python 3.10+).

```python
def http_status(code):
    match code:
        case 200:
            return "OK"
        case 404:
            return "Not Found"
        case _:
            return "Unknown"
```
*Matches complex data structures and patterns.*

---

## 64. The `f-string` Formatting

Efficient string interpolation (Python 3.6+).

```python
name = "Sunny"
age = 25
print(f"{name} is {age} years old.")
```
*Embed expressions directly in strings.*

---

## 65. The `__name__` and `__file__` Attributes

Special attributes for modules.

```python
print(__name__)  # "__main__" or module name
print(__file__)  # Path to the file
```
*Useful for debugging and module introspection.*

---

## 66. The `__dict__` Attribute

Access an object's attribute dictionary.

```python
class Demo:
    def __init__(self):
        self.x = 1

d = Demo()
print(d.__dict__)  # {'x': 1}
```
*Shows all instance attributes.*

---

## 67. The `__call__` Method

Make objects callable like functions.

```python
class Adder:
    def __call__(self, a, b):
        return a + b

add = Adder()
print(add(2, 3))  # 5
```
*Enables function-like behavior for objects.*

---

## 68. The `__getitem__`, `__setitem__`, and `__delitem__` Methods

Custom item access in classes.

```python
class MyList:
    def __init__(self):
        self.data = [1, 2, 3]
    def __getitem__(self, index):
        return self.data[index]

ml = MyList()
print(ml[1])  # 2
```
*Control how items are accessed, set, or deleted.*

---

## 69. The `__iter__` and `__next__` Methods

Custom iterator objects.

```python
class Counter:
    def __init__(self, n):
        self.n = n
        self.i = 0
    def __iter__(self):
        return self
    def __next__(self):
        if self.i < self.n:
            self.i += 1
            return self.i
        raise StopIteration

for num in Counter(3):
    print(num)
```
*Implement custom iteration logic.*

---

## 70. The `__enter__` and `__exit__` Methods

Custom context manager support.

```python
class Resource:
    def __enter__(self):
        print("Start")
        return self
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("End")

with Resource():
    print("Using resource")
```
*Manage resources with `with` statement.*

---

## 71. The `__repr__` and `__format__` Methods

Custom string representations.

```python
class Demo:
    def __repr__(self):
        return "Demo()"
    def __format__(self, format_spec):
        return f"Demo formatted: {format_spec}"

d = Demo()
print(repr(d))
print(f"{d:custom}")
```
*Control how objects are displayed and formatted.*

---

## 72. The `__eq__`, `__lt__`, and Other Comparison Methods

Custom comparison logic.

```python
class Number:
    def __init__(self, value):
        self.value = value
    def __eq__(self, other):
        return self.value == other.value

a = Number(5)
b = Number(5)
print(a == b)  # True
```
*Define equality and ordering for objects.*

---

## 73. The `__hash__` Method

Enable objects to be used in sets and as dict keys.

```python
class Demo:
    def __hash__(self):
        return 42

d = Demo()
print(hash(d))
```
*Customizes object hashing.*

---

## 74. The `__doc__` Attribute

Access documentation strings.

```python
def func():
    """This is a docstring."""
print(func.__doc__)
```
*Retrieves function or class documentation.*

---

## 75. The `__annotations__` Attribute

Access type annotations.

```python
def add(a: int, b: int) -> int:
    return a + b

print(add.__annotations__)
```
*Shows type hints for functions and classes.*

---

## 76. The `__all__` Attribute

Control module exports.

```python
__all__ = ["func1", "ClassA"]
```
*Defines public API for `from module import *`.*

---

## 77. The `__import__()` Function

Dynamic module import.

```python
math = __import__("math")
print(math.sqrt(9))
```
*Import modules programmatically.*

---

## 78. The `memoryview` Object

Efficient access to buffer data.

```python
data = bytearray(b"hello")
mv = memoryview(data)
print(mv[0])  # 104
```
*Manipulate binary data without copying.*

---

## 79. The `setattr()`, `getattr()`, and `hasattr()` Functions

Dynamic attribute access.

```python
class Demo:
    pass

d = Demo()
setattr(d, "x", 10)
print(getattr(d, "x"))  # 10
print(hasattr(d, "x"))  # True
```
*Set, get, and check attributes dynamically.*

---

## 80. The `globals()` and `locals()` Functions

Access global and local symbol tables.

```python
x = 5
print(globals()["x"])  # 5

def func():
    y = 10
    print(locals()["y"])  # 10
func()
```
*Inspect current variable scopes.*

## Arrays vs Lists

Both arrays and lists store sequences of items, but they differ in functionality and usage:

| Feature      | List                          | Array (`array` module)           |
|--------------|------------------------------|----------------------------------|
| Data types   | Can hold mixed types         | Must hold same data type         |
| Syntax       | `[]`                         | `array.array(typecode, items)`   |
| Flexibility  | Very flexible                | More memory-efficient for numbers|
| Methods      | Rich set of methods          | Fewer, specialized methods       |

**Example:**

```python
# List: can hold mixed types
my_list = [1, "two", 3.0]

# Array: must specify type, only numbers
import array
my_array = array.array('i', [1, 2, 3])
```

*Use lists for general-purpose sequences; use arrays for large numeric data where memory efficiency matters.*