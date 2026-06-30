#   lambda function :   It is a small, anonymous function defined with the lambda keyword. Unlike standard functions
#                       defined with def, they do not have a name and are restricted to a single expression.

#   Syntax
'''
lambda arguments: expression
'''

#   lambda      :   The keyword used to define the function.
#   arguments   :   The inputs to the function (you can have multiple, separated by commas).
#   expression  :   A single piece of code that is evaluated and returned. Note: You cannot include multiple lines
#                   or statements like for, while, or return.

#   1. Basic Lambda (Single Argument)   :   This function takes one argument and squares it.
square = lambda x: x ** 2
print("Square of number using lambda function: ",square(5))  # Output: 25

#   2. Multiple Arguments   :   Lambdas can take as many arguments as needed, similar to regular functions.
add = lambda a, b: a + b
print("add two numbers: ",add(10, 15))  # Output: 25

#   3. Filtering Sequences (filter())   :   Lambdas are heavily used with the built-in filter() 
#                                           function to extract specific items from a list based on a condition.

numbers = [1, 2, 3, 4, 5, 6, 7, 8]
# Keep only even numbers
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print("Even numbers: ",even_numbers)  # Output: [2, 4, 6, 8]

#   4. Transforming Sequences (map())   :   Use map() with a lambda to apply a specific operation to every single item 
#                                           in an iterable.

numbers = [1, 2, 3, 4, 5]
# Multiply every number by 2
doubled = list(map(lambda x: x * 2, numbers))
print("multiply every number by 2: ",doubled)  # Output: [2, 4, 6, 8]

#   5. Sorting Complex Data (sorted())  :   Lambdas serve as the key parameter to specify custom sorting logic for lists 
#   
#                                         and dictionaries.
# List of tuples representing (Name, Age)
people = [("Alice", 30), ("Bob", 25), ("Charlie", 35)]
# Sort by age (the second element, index 1, in each tuple)
people_sorted = sorted(people, key=lambda person: person[1])
print("sorting the list: ",people_sorted)  # Output: [('Bob', 25), ('Alice', 30), ('Charlie', 35)]
