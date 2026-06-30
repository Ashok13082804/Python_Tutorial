#   Python Operators    :   Operators are symbols used to perform operations on variables and values.
#   Types:

#   1. Arithmetic Operators  : use to perform mathematical operation

#               Operator  | Meaning        
#                -------- | -------------- 
#                +        | Addition       
#                -        | Subtraction    
#                *        | Multiplication 
#                /        | Division    (quotient in decimal)     
#                %        | Modulus     (remainder) 
#                //       | Floor Division      (quotient in integer)   
#                **       | Exponent or finds the power calculations like 2**2 = 4

print("arithmetic Operators:")
a = 10
b = 3
print("addition:",a + b)   # 13
print("subtraction: ",a - b)   # 7
print("multiplication: ",a * b)   # 30
print("division: ",a / b)   # 3.3333
print("Modulo division print the remainder: ",a % b)   # 1
print("Floor division print: ",a // b)  # 3
print("power of a and b: ",a ** b)  # 1000
print()

#   2. Comparison (Relational) Operators    :   find the relation between two variables and return or print only True or False

#                   | Operator | Meaning               |
#                   | -------- | --------------------- |
#                   | ==       | Equal                 |
#                   | !=       | Not Equal             |
#                   | >        | Greater Than          |
#                   | <        | Less Than             |
#                   | >=       | Greater Than or Equal |
#                   | <=       | Less Than or Equal    |

print("Relational Operators:")
a = 10
b = 20
print("a is equal to b: ",a == b)   # False
print("a is not equal to b: ",a != b)   # True
print("a is greater than b: ",a > b)    # False
print("a is less than b: ",a < b)    # True
print("a is greater than or equal to b: ",a >= b)   # False
print("a is less than or equal to b: ",a <= b)   # True
print()

#   3. Assignment Operators :   used in programming to store, update, and manipulate values within variables.

#                       | Operator | Meaning                 |
#                       | -------- | ----------------------- |
#                       | =        | Assign                  |
#                       | +=       | Add and Assign          |
#                       | -=       | Subtract and Assign     |
#                       | *=       | Multiply and Assign     |
#                       | /=       | Divide and Assign       |  (quotient with decimal)
#                       | %=       | Modulus and Assign      |
#                       | //=      | Floor Divide and Assign |  (quotient with integer)
#                       | **=      | Power and Assign        |
print("Assignment Operators:")
a = 10     #    assign
a -= 2
print("after subtract and assign: ",a)  # 13
a *= 2
print("after multiply and assign: ",a)  # 26
a /= 2
print("after divide and assign: ",a)  
a=int(a)
a //=8
print("after floor divide and assign: ",a)
a += 5
print("after add and assign: ",a)  # 15
a%=5
print("after modulos and assign: ",a)
a += 5
print("after add and assign: ",a)
a**=2
print("after power and assign: ",a)
print()

#   4. Logical Operators    :   Symbols or words used to connect and evaluate conditional statements, typically returning a 
#                               Boolean value (either True or False)

#               | Operator | Meaning     |          0 = False       and        1 = True
#               | -------- | ----------- |
#               | and      | Logical AND |      1 and 1 = 1     ->   1 and 0 = 0    ->     0 and 1 = 0   ->    0 and 0 = 0
#               | or       | Logical OR  |      1 or 1 = 1  ->   1 or 0 = 1   ->    0 or 1 = 1   ->     0 or 0 = 0
#               | not      | Logical NOT |      1 Not 1 = 0     -->        1 Not 0 = 1

print("Logical operator:")
a = 10
b = 20
print("and operator: ",a < b and b > 15)  # True
print("or operatore: ",a > b or b > 15)   # True
print("not operator: ",(a > b))        # True
print()


#   Bitwise operator : symbols used in programming to perform operations directly on the binary representations 
#                        (zeros and ones) of numbers

#               | Operator | Meaning     |
#               | -------- | ----------- |
#               |   &      | AND         |  1 & 1 = 1     ->   1 & 0 = 0    ->     0 & 1 = 0   ->    0 & 0 = 0
#               |   |      | OR          |  1 | 1 = 1  ->   1 | 0 = 1   ->    0 | 1 = 1   ->     0 | 0 = 0
#               |   ^      | XOR         |  1 ^ 1 = 0  ->   1 ^ 0 = 1   ->    0 ^ 1 = 1   ->     0 ^ 0 = 0
#               |   ~      | NOT         |  1 ~ 1 = 0     -->        1 ~ 0 = 1
#               |  <<      | Left Shift  |  (5 << 1 = 10)   ->  0000 0101   ->  Shift left by 1: 0000 1010
#               |  >>      | Right Shift |  (20 >> 2 = 5)   ->  0001 0100   ->  Shift right by 2: 0000 0101

print("Bitwise operator: ")
a = 5
b = 3
print("Bitwise and: ",a & b)   # 1
print("Bitwise or: ",a | b)   # 7
print("Bitwise Xor: ",a ^ b)   # 6
print("Bitwise not: ",~a)      # -6
print("Bitwise left shift: ",a << 1)  # 10
print("Bitwise right shift: ",a >> 1)  # 2
print()


#   6. Membership Operators : used to test whether a value or variable exists within a sequence or iterable collection

#               | Operator | Meaning     |
#               | -------- | ----------- |
#               | in       | Present     |
#               | not in   | Not Present |

print("Membership operators:")
nums = [10, 20, 30]
print("20 in nums: ",20 in nums)      # True
print("40 in nums: ",40 in nums)      # False
print("40 not in nums: ",40 not in nums)  # True
print()

#   7. Identity Operators : used to compare the memory locations of two objects to determine if they    
#                           are the exact same instance in memory

#              | Operator | Meaning          |
#              | -------- | ---------------- |
#              | is       | Same Object      |
#              | is not   | Different Object |

print("Identity Operators:")
a = [1, 2]
b = a
c = [1, 2]

print("a in b: ",a is b)      # True
print("a in c: ",a is c)      # False
print("a not in c: ",a is not c)  # True
print()

#   8. Conditional (Ternary) Operator  :  a compact, one-line expression used to evaluate a condition and return a value
#   Syntax : value_if_true if condition else value_if_false

print("Conditional (Ternary) Operator")
age = 18
result = "Adult" if age >= 18 else "Minor"
print("the person is adult or minor: ",result)
