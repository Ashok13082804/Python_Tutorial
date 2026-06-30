#   A mathematical function in Python is a block of reusable code that takes one or more numerical inputs, applies a 
#   specific mathematical rule, and returns a single numerical output.

#   import math

#   Types of Math Functions in Python   :   Python divides its mathematical functions into distinct operational categories.
#       1. Number-Theoretic & Rounding Functions    :       These functions handle basic operations on integers and 
#                                                   floating-point numbers, including rounding, factors, and signs.
#           1.  math.ceil(x)        :   Rounds a number up to the nearest integer.
#           2.  math.floor(x)       :   Rounds a number down to the nearest integer.
#           3.  math.factorial(x)   :   Multiplies a series of descending natural numbers.
#           4.  math.gcd(x, y)      :   Computes the greatest common divisor.

#       2. Power, Logarithmic, & Exponential Functions  :   These track scaling, compounding growth, and roots.
#           1.  math.sqrt(x): Evaluates the square root of a positive number.
#           2.  math.pow(x, y): Raises a base number to a specific power.
#           3.  math.log(x, [base]): Calculates the logarithm to a specified base.

#       3. Trigonometric & Angular Functions    :   These compute geometric triangle relationships and convert 
#                                                   coordinate systems.
#           1.  math.sin(x)         :   Determines the sine of an angle given in radians.
#           2.  math.cos(x)         :   Determines the cosine of an angle given in radians.
#           3.  math.radians(x)     :   Converts an angle measurement from degrees to radians.

import math

# 1. Rounding up
print("Ceil of 3.1:", math.ceil(3.1))
print()

# 2. Rounding down
print("Floor of 3.9:", math.floor(3.9))
print()

# 3. Absolute float value
print("Absolute value of -10:", math.fabs(-10))
print()

# 4. Factorial operation
print("Factorial of 5:", math.factorial(5))
print()

# 5. Greatest Common Divisor
print("GCD of 24 and 36:", math.gcd(24, 36))
print()

# 6. Square root extraction
print("Square root of 64:", math.sqrt(64))
print()

# 7. Exponentiation power
print("2 raised to power 4:", math.pow(2, 4))
print()

# 8. Logarithmic computation
print("Natural log of e:", math.log(math.e))
print()

# 9. Sine trigonometric function
print("Sine of pi/6 radians:", math.sin(math.pi / 6))
print()

# 10. Cosine trigonometric function
print("Cosine of pi/3 radians:", math.cos(math.pi / 3))
