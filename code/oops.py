"""
Object-Oriented Programming (OOP) in Python: The Four Pillars + Composition

1. Encapsulation
2. Abstraction
3. Inheritance
4. Polymorphism
5. Composition

Each section includes a description, code example, and sample output.
"""

# 1. Encapsulation
print("=== Encapsulation ===")
# Encapsulation restricts direct access to some of an object's components,
# which is achieved using private variables and getter/setter methods.

class Car:
    def __init__(self, make, model, year):
        self.make = make      # public
        self.model = model    # public
        self.__year = year    # private

    def get_year(self):
        print(self.__year)

    def set_year(self, year):
        if year > 2000:
            self.__year = year
        else:
            print("Year must be greater than 2000")    

my_car = Car("Toyota", "Corolla", 2021)
my_car.set_year(2022)
my_car.get_year()
# Output:
# 2022

# 2. Abstraction
print("\n=== Abstraction ===")
# Abstraction hides complex implementation details and shows only the necessary features.
# Abstract classes and methods define a blueprint for other classes.

from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("Bark!")   

class Cat(Animal):
    def sound(self):
        print("Meow!") 

dog = Dog()
cat = Cat()
dog.sound()
cat.sound()
# Output:
# Bark!
# Meow!

# 3. Inheritance
print("\n=== Inheritance ===")
# Inheritance allows a class to inherit attributes and methods from another class.

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} makes a sound!")

class Dog(Animal):
    def speak(self):
        print(f"{self.name} barks!")

class Cat(Animal):
    def speak(self):
        print(f"{self.name} meows!")

dog = Dog("Buddy")
cat = Cat("Whiskers")

dog.speak()
cat.speak()
# Output:
# Buddy barks!
# Whiskers meows!

# 4. Polymorphism
print("\n=== Polymorphism ===")
# Polymorphism allows objects of different classes to be treated as objects of a common superclass.
# The same method name can be used for different types.

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        raise NotImplementedError("Subclass must implement this method")

class Dog(Animal):
    def speak(self):
        print(f"{self.name} barks!")

class Cat(Animal):
    def speak(self):
        print(f"{self.name} meows!")

dog = Dog("Buddy")
cat = Cat("Whiskers")

animals = [dog, cat]

for animal in animals:
    animal.speak()
# Output:
# Buddy barks!
# Whiskers meows!

# 5. Composition
print("\n=== Composition ===")
# Composition is a design principle where one class contains an object of another class,
# allowing complex types to be built from simpler ones.

class Engine:
    def start(self):
        print("Engine started.")

class Car:
    def __init__(self, make, model):
        self.make = make
        self.model = model
        self.engine = Engine()  # Car 'has-a' Engine

    def start(self):
        print(f"{self.make} {self.model} is starting...")
        self.engine.start()

my_car = Car("Honda", "Civic")
my_car.start()
# Output:
# Honda Civic is starting...
# Engine started.
