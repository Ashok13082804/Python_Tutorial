#   What is OOP?
#   Object-Oriented Programming (OOP) is a programming paradigm that organizes code using Classes and Objects.
#   Real-Life Example   ->  Car → Class     ->  BMW Car → Object

#   A class acts as a blueprint, while an object is the actual instance created from that blueprint.

#   Why OOP?
#   Advantages
#       1.  Code Reusability
#       2.  Easy Maintenance
#       3.  Better Security
#       4.  Modularity
#       5.  Real-world Modeling
#       6.  Easy Debugging

#   Disadvantages
#       1.  More Memory Usage
#       2.  Complex for Small Programs
#       3.  Longer Development Time
#       4.  Learning Curve

#   Class and Object
#   Class Definition    :   A class is a blueprint for creating objects.
#   Syntax
'''
class ClassName:
    pass
'''

#   Example
class Student:
    name = "Ashok"

#   Object Definition   :   An object is an instance of a class.
#   Example
class Student:
    name = "Ashok"

s1 = Student()
print("object name: ",s1.name)              #   Output  :   Ashok
print()

#   Constructor :   A constructor initializes object data automatically when an object is created.
#   Python uses:    __init__()

#   Default Constructor
class Student:
    def __init__(self):
        print("Constructor Called")

s1 = Student()      #   Output  :   Constructor Called
print()

#   Parameterized Constructor
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = Student("Ashok", 21)
print("parameterised constructor: ")
print(s1.name)
print(s1.age)   #   Output  Ashok   21
print()

# Constructor with Methods
print("Constructor with method: ")
class Student:
    def __init__(self, name):
        self.name = name

    def display(self):
        print("Name:", self.name)

s1 = Student("Ashok")
s1.display()
print()

#   self Keyword    :   self refers to the current object.
class Student:

    def show(self):
        print("Hello")

s1 = Student()
print("use of the self keyword: ")
s1.show()
print()

#   Python internally converts:
print("internally converts")
Student.show(s1)
print()

#   Instance Variables
class Student:
    def __init__(self, name):
        self.name = name    #  instantly assign the value in the variable

s1 = Student("Ashok")
print("Instance Variable")
print(s1.name)
print()

#   Instance Methods
class Student:
    def display(self):
        print("Display Method")

s1 = Student()
print("Instance method")
s1.display()
print()


#   Class Variables     :   Shared by all objects.
print("class variables")
class Student:
    college = "ABC College"

s1 = Student()
s2 = Student()
print(s1.college)
print(s2.college)
print()

#   Class Method
class Student:
    college = "ABC"

    @classmethod
    def show(cls):
        print(cls.college)
print("Class methods")
Student.show()
print()

#   Static Method   :   static method is the function cannot be changed its final
class Student:
    @staticmethod
    def add(a, b):
        print(a + b)
print("Static Methods")
Student.add(10, 20)

#   Types of Variables in OOP

#               | Variable Type     | Description       |
#               | ----------------- | ----------------- |
#               | Instance Variable | Belongs to Object |
#               | Class Variable    | Shared by Class   |
#               | Local Variable    | Inside Method     |


#   Types of Methods in OOP

#               | Method          | Purpose            |
#               | --------------- | ------------------ |
#               | Instance Method | Access Object Data |
#               | Class Method    | Access Class Data  |
#               | Static Method   | Utility Functions  |



