#   4 Pillars of OOP
#        1.  Encapsulation
#        2.  Inheritance
#        3.  Polymorphism
#        4.  Abstraction

#   1. Encapsulation
#   Definition  :   Wrapping data and methods into a single unit.
#   Advantages
#       1.  Data Security
#       2.  Data Hiding
#       3.  Better Control

#   Types
#       1.  Public
#       2.  Protected
#       3.  Private
#       4.  Public Member

#   Creating a public class
class Student:
    def __init__(self):
        self.name = "Ashok"

s1 = Student()
print("public member in encapsulation")
print(s1.name)
print()

#   Protected Member    :   Single underscore   '_'
class Student:
    def __init__(self):
        self._name = "Ashok"

s1 = Student()
print("Protected member in encapsulation")
print(s1._name)
print()

#   Private Member  :   Double underscore   '__'
class Student:
    def __init__(self):
        self.__name = "Ashok"

    def display(self):
        print(self.__name)

s1 = Student()
print("private member in encapsularion")
s1.display()    #   Output  :   Ashok
print()

# Getter and Setter
class Student:

    def __init__(self):
        self.__age = 20         #   initialise the private member

    def get_age(self):          #  return the age 
        return self.__age

    def set_age(self, age):     #   set the age
        self.__age = age

s1 = Student()
print("getting the age before setting the age")
print(s1.get_age())
print()

print("getting the age after setting the age")
s1.set_age(25)
print(s1.get_age())

