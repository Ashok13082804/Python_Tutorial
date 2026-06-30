#   What is Module in python?   :   A Python module is a simple file containing Python code—such as functions, classes,
#                                   and variables—saved with a .py extension. Modules split large programs into smaller, 
#                                   manageable, and reusable files to keep code organized.

#   Types of Python Modules     :   Python modules fall into three main categories.
#       1. Built-in Modules     :   
#               These modules come pre-installed with Python. You can use them immediately without installing external files.
#               Example: math, os, random, datetime.

# Import the built-in math module
import math

# Use the square root function from math
print("Math function: ",math.sqrt(16))  # Output: 4.0

#       2. User-Defined Modules  :  
#               These are custom files you create yourself to store your own functions and keep your project tidy.
#               Example: A file named calculator.py containing math logic.

# Step 1: Create a file named calculator.py
# Save the following code inside it:
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

# Step 2: Import and use it in your main.py script
print("addition of two numbers: ",add(5, 3))       # Output: 8
print("subtract of tow numbers: ",subtract(10, 4))  # Output: 6



#       3. Third-Party Modules      :   
#               These modules are built by external developers. You must install them using Python's package manager (pip)
#               before importing them.Example: requests, numpy, pandas.

#   Run this in your terminal to install an external library
'''
pip install requests
# Import the installed third-party module
import requests

# Fetch data from a public API webpage
response = requests.get("https://github.com")
print(response.status_code)  # Output: 200

'''
