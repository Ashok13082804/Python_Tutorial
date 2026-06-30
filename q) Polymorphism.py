#   4 Pillars of OOP
#        1.  Encapsulation
#        2.  Inheritance
#        3.  Polymorphism
#        4.  Abstraction


#   3.  Polymorphism    :   Python is an Object-Oriented Programming (OOP) concept that allows different objects to respond to the 
#                       same method call in their own unique ways

#   1. Method Overloading   :   The ability to define multiple methods with the same name but different signatures (parameters)
#                               within the same class.
#      Python Behavior  :   Python does not support traditional method overloading
#                               by default. If you define two methods with the same name, Python only keeps the last one. 
#                               However, you can cleanly simulate this behavior using default arguments or variable-length 
#                               arguments (*args, **kwargs)

print("Method Overloading: ")
class Calculator:
    # Simulating overloading using default parameters (None)
    def add(self, a, b, c=None):
        if c is not None:
            return a + b + c
        return a + b

# Execution
calc = Calculator()
print("Overloading (2 args):", calc.add(5, 10))     # Output: 15
print("Overloading (3 args):", calc.add(5, 10, 20)) # Output: 35
print()

#   2. Method Overriding    :   Occurs when a child class redefines a method that it inherited from a parent class to provide 
#                               a specific implementation.
#          Python Behavior  :   Fully supported at runtime. It allows subclasses to 
#                               alter or extend behaviors while retaining the original method signature

print("Method Overriding: ")
class Animal:
    def make_sound(self):
        return "Some generic sound"

class Dog(Animal):
    # Overriding the parent class method
    def make_sound(self):
        return "Bark!"

class Cat(Animal):
    # Overriding the parent class method
    def make_sound(self):
        return "Meow!"

# Execution
animals = [Dog(), Cat(), Animal()]
for animal in animals:
    print(f"Overriding ({type(animal).__name__}):", animal.make_sound())
# Output: Bark!, Meow!, Some generic sound
print()


#   3. Duck Typing  :   A programming philosophy stating: "If it walks like a duck and quacks like a duck, it's a duck." 
#                       compatibility is determined by the presence of specific methods and behaviors, not by the class 
#                       inheritance tree.

#   Python Behavior  :   Python does not explicitly check object types before calling a method; it only cares that the 
#                        object exposes the requested interface at execution time

print("Duck Typing: ")
class Whale:
    def swim(self):
        return "Swimming in the ocean."

class Submarine:
    def swim(self):
        return "Submerging underwater."

# This function does not care about inheritance, only the 'swim' method
def perform_action(aquatic_object):
    print("Duck Typing:", aquatic_object.swim())

# Execution
perform_action(Whale())      # Output: Swimming in the ocean.
perform_action(Submarine())  # Output: Submerging underwater.
print()

#   4. Magic Typing (Operator Overloading)  :   Redefining the behavior of built-in operators (like +, *, ==) for custom 
#                                               classes using Python's special double-underscore methods, known as dunder or 
#                                               magic methods.
#   Python Behavior     :   When you use an operator on an object, Python looks for its corresponding magic method 
#                           (e.g., __add__ for +) inside the object's class blueprint

print("Magic Typing: ")
class FinancialBook:
    def __init__(self, earnings):
        self.earnings = earnings

    # Overloading the '+' operator using the __add__ magic method
    def __add__(self, other):
        return FinancialBook(self.earnings + other.earnings)

    # Overloading the string representation using __str__
    def __str__(self):
        return f"${self.earnings}"

# Execution
quarter_1 = FinancialBook(5000)
quarter_2 = FinancialBook(7500)

# The '+' operator triggers __add__ behind the scenes
total_revenue = quarter_1 + quarter_2 
print("Magic Typing (Operator Overloading):", total_revenue) # Output: $12500
print()


print("Simple Polymorphisms: ")
class Dog:
    def sound(self):
        return "Bark!"

class Cat:
    def sound(self):
        return "Meow!"

# Create a list containing different objects
pets = [Dog(), Cat()]

# Run the exact same method name on both
for pet in pets:
    print(pet.sound())
