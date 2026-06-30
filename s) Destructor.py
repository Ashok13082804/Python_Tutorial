
#   A destructor is a special method in a class called automatically when an object is destroyed.

print("Destructor: ")
class Person:
    # The Constructor
    def __init__(self, name):
        self.name = name
        print(f"Hey! {self.name} just arrived.")

    # The Destructor
    def __del__(self):
        print(f"Bye! {self.name} is leaving.")

# 1. Create the object
person1 = Person("Alice")

# 2. Delete the object manually
del person1
print()



print("Destructor using abastract method: ")
from abc import ABC, abstractmethod

class Person(ABC):

    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name

    @abstractmethod
    def role(self):
        pass

class Student(Person):

    def role(self):
        print("Student")

class Teacher(Person):

    def role(self):
        print("Teacher")

s = Student("Ashok")
t = Teacher("Kumar")

print(s.get_name())
s.role()

print(t.get_name())
t.role()

