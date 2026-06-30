#   4 Pillars of OOP
#        1.  Encapsulation
#        2.  Inheritance
#        3.  Polymorphism
#        4.  Abstraction


#   4.  Abstraction :   the process of hiding complex internal details and showing only the essential features to the user.

#       1.  Abstract Class  :   A master blueprint class that cannot be used to create objects directly.

#       2.  Abstract Method     :   A placeholder method inside the abstract class that has no code logic (pass). 
#                                   It forces any child class to write its own version of that method.

print("Abstraction: ")
from abc import ABC, abstractmethod

# 1. The Blueprint (Abstract Class)
class RemoteControl(ABC):
    
    @abstractmethod
    def press_power_button(self):
        pass  # No code here, just a rule that child classes must follow

# 2. The Actual Implementation (Child Class)
class SonyRemote(RemoteControl):
    
    def press_power_button(self):
        print("Sony TV is turning ON...")

# 3. Using the Code
# my_remote = RemoteControl()  <-- This would crash because RemoteControl is just a blueprint!

my_remote = SonyRemote()
my_remote.press_power_button()  # Output: Sony TV is turning ON...
print()

#   Advantages
#       1.  Security
#       2.  Simplicity
#       3.  Maintainability

from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

class Car(Vehicle):

    def start(self):
        print("Car Started")

c = Car()
c.start()


#                   | Encapsulation         | Abstraction           |
#                   | --------------------- | --------------------- |
#                   | Hides Data            | Hides Implementation  |
#                   | Uses Access Modifiers | Uses Abstract Classes |
#                   | Security              | Simplicity            |

