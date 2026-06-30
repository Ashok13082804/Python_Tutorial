#   4 Pillars of OOP
#        1.  Encapsulation
#        2.  Inheritance
#        3.  Polymorphism
#        4.  Abstraction

#   2. Inheritance
#   Definition  :   Acquiring properties from another class.
#   Advantages
#       1.  Code Reusability
#       2.  Easy Maintenance
#       3.  Less Redundancy

#   Types of Inheritance
#   1. Single Inheritance   :   A single child class derives directly from a single parent class.

print("Single Inheritance:  ")
class Vehicle:              # Parent class
    def __init__(self, brand):
        self.brand = brand

    def start_engine(self):
        return f"The {self.brand} engine is running."

class Car(Vehicle):         # Child class inheriting from Vehicle
    def drive(self):
        return f"The {self.brand} car is driving on the road."

# Execution
my_car = Car("Toyota")
print(my_car.start_engine())  # Inherited method
print(my_car.drive())         # Child method
print()

#   2. Multiple Inheritance     :   A single child class inherits characteristics from multiple independent base classes.   

print("Multiple Inheritance:    ")
class Flyer:                        # First Parent class
    def fly(self):
        return "Flying high in the sky."

class Swimmer:                      # Second Parent class
    def swim(self):
        return "Swimming deep in the water."


class Duck(Flyer, Swimmer):         # Child class inheriting from both Flyer and Swimmer
    def quack(self):
        return "Quack Quack!"

# Execution
donald = Duck()
print(donald.fly())   # From Flyer
print(donald.swim())  # From Swimmer
print(donald.quack()) # From Duck
print()

#   3.  Multilevel Inheritance  :   Classes form a linear chain where a derived class inherits from another derived class 
#                                   (Grandparent → Parent → Child).

print("Multilevel Inheritance:  ")
class Grandfather:              # Grandparent class
    def gold_mine(self):
        return "Inherited grandfather's gold mine."

class Father(Grandfather):      # Parent class inheriting from Grandfather
    def business(self):
        return "Inherited father's business."

class Son(Father):              # Child class inheriting from Father
    def salary(self):
        return "Earning personal salary."

# Execution
junior = Son()
print(junior.gold_mine())  # From Grandparent
print(junior.business())   # From Parent
print(junior.salary())     # From Child
print()

#   4. Hierarchical Inheritance     :   One primary base class serves as the foundation for multiple specialized child classes

print("Hierarchical Inheritance: ")
class Employee:                     # Shared Parent class
    def __init__(self, name):
        self.name = name

    def attend_meeting(self):
        return f"{self.name} is attending the company sync."

class Developer(Employee):          # Child class 1
    def write_code(self):
        return f"{self.name} is writing Python scripts."

class Designer(Employee):           # Child class 2
    def create_ui(self):
        return f"{self.name} is creating Figma wireframes."

# Execution
dev = Developer("Alice")
design = Designer("Bob")

print(dev.attend_meeting())  # Shared method
print(dev.write_code())      # Developer unique method
print(design.attend_meeting()) # Shared method
print(design.create_ui())     # Designer unique method
print()



#   5. Hybrid Inheritance   :   A complex architecture blending two or more inheritance styles. 
#                   Python resolves method conflicts in hybrid structures using the Method Resolution Order (MRO) algorithm

print("Hybrid Inheritance: ")

class University:                               # Base Parent class
    def show_uni(self):
        return "Welcome to Python University."

class TechBranch(University):                   # Branch 1 (Hierarchical from University)
    def show_tech(self):
        return "This is the Technology Branch."

class ManagementBranch(University):             # Branch 2 (Hierarchical from University)
    def show_management(self):
        return "This is the Management Branch."

# Final Child combining both branches (Multiple Inheritance)
# Together, this layout forms a Diamond / Hybrid structure
class Scholar(TechBranch, ManagementBranch):
    def show_scholar(self):
        return "Scholar studying both fields."

# Execution
student = Scholar()
print(student.show_uni())        # From University
print(student.show_tech())       # From TechBranch
print(student.show_management()) # From ManagementBranch
print(student.show_scholar())    # From Scholar

# Displaying Method Resolution Order (MRO)
print("\nMRO Chain:", [cls.__name__ for cls in Scholar.__mro__])