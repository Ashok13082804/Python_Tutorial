#   Exception handling  :   programming mechanism used to intercept, manage, and respond to runtime errors safely without 
#                           abruptly terminating or crashing the program

#   The Core Mechanics:
#   Python manages exceptions using a dedicated block syntax containing up to four distinct parts:
#       1.  try: Encloses code that could potentially throw an error during execution.
#       2.  except: Catches and handles the specific error if it occurs inside the try block.
#       3.  else: Contains code that runs only if the try block completes error-free.
#       4.  finally: Houses cleanup operations that must execute no matter what happened prior.

print("Exceptional Handling: ")
try:
    # Code that might cause an error
    number = int(input("Enter a denominator: "))
    result = 10 / number
except ZeroDivisionError:
    # Runs only if division by zero happens
    print("Error: You cannot divide by zero.")
except ValueError:
    # Runs only if text-to-integer conversion fails
    print("Error: Please input a valid integer number.")
else:
    # Runs only if no errors occurred
    print(f"Success! The result is {result}")
finally:
    # Always runs at the end
    print("Cleanup operations completed.")
print()

#   Classification of Exceptions
#           Python categorizes exceptions into two primary types: built-in exceptions provided by the system, and user-defined 
#           exceptions built custom by developers.
#    1. Built-in Exceptions
#       These are predefined errors that the standard Python interpreter triggers when it hits an operational wall.
#       1.  ZeroDivisionError   : Triggered when the denominator of a division or modulo operation is zero.
#       2.  ValueError  : Triggered when a function receives an argument with the right data type but an inappropriate value
#       3.  TypeError   : Triggered when an operation is applied to an object of an incorrect data type.
#       4.  IndexError  : Triggered when trying to access a sequence index that falls outside its valid boundaries.
#       5.  KeyError    : Triggered when searching for a dictionary key that does not exist.
#       6.  FileNotFoundError   : Triggered when an application tries to access or open a file path that cannot be found.

# Demonstrating a mix of common Built-in Exceptions
print("Built-in exception: ")
try:
    # Example of a potential TypeError
    greeting = "Hello" + 5  
except TypeError as error:
    print(f"Caught standard TypeError: {error}")

try:
    # Example of a potential IndexError
    my_list = [10, 20]
    print(my_list[5])
except IndexError as error:
    print(f"Caught standard IndexError: {error}")
print()

#   2. User-Defined (Custom) Exceptions:
#           Developers can create their own custom exception types to handle specific business logic or unique domain
#           validation constraints. They are created by subclassing Python's root Exception class

#   # Step 1: Define a custom exception inheriting from standard Exception
print("User define exception: ")
class InvalidAgeError(Exception):
    """Exception raised when an entered age violates boundary rules."""
    def __init__(self, age, message="Age must be within a realistic 0-120 range."):
        self.age = age
        self.message = message
        super().__init__(self.message)

# Step 2: Use the custom exception in business logic
def verify_user_profile(age):
    if age < 0 or age > 120:
        # Use the raise keyword to manually trigger the exception
        raise InvalidAgeError(age)
    print(f"Profile created successfully for age {age}.")

# Step 3: Handle the exception gracefully
try:
    verify_user_profile(150)
except InvalidAgeError as error:
    print(f"Validation Failure: {error.message} (Received: {error.age})")
print()