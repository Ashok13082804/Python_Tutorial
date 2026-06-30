#   Conditional Statements in Python    :   A conditional statement is used to make decisions in a program.
#           It checks a condition and executes a block of code based on whether the condition is True or False.

#   Real-Life Example
#   Suppose:    If it rains → Take an umbrella.     else    Otherwise → Go normally.
#   This is a decision-making process, just like conditional statements in Python.

#   Types of Conditional Statements
#   if
#   if-else
#   if-elif-else (Else-If Ladder)
#   Nested if
#   Match-Case (Switch Case in Python)

#   1. if Statement
#   Theory  :   The if statement executes a block of code only when the condition is True.

#   syntax :
'''
if condition:
    statement
'''
#   Problem     :   Check whether a number is positive.             num = 10
num = 10                                      #                         num > 0 ?
if num > 0:                                             #                  |
    print("Positive Number")                                 #            True
print()                                                 #                   |
                                                         #           Print Positive

#   2. if-else Statement
#   Theory  :   When the condition is True, the if block executes.  When the condition is False, the else block executes.
#   Syntax
'''
if condition:
    statement
else:
    statement
'''

#   Problem :   Check whether a number is even or odd.                  num = 7
num = 7                                                        #       num%2==0 ?
if num % 2 == 0:                                               #         /   \
    print("Even")                                              #      True   False
else:                                                          #        |       |
    print("Odd")                                               #     Even      Odd
print()


#   3. if-elif-else Ladder
#   Theory  :   Used when there are multiple conditions.    Python checks conditions one by one.
#   The first True condition is executed.
#   Syntax
'''
if condition1:
    statement
elif condition2:
    statement
elif condition3:
    statement
else:
    statement
'''

#   Practical Example   :   Problem :   Find grade from marks.          Marks = 78

                                                            #        marks>=90 ?
marks = 78                                                  #         /    \
if marks >= 90:                                             #       Yes     No
    print("Grade A")                                        #       A        |
elif marks >= 75:                                           #             marks >=75 ?
    print("Grade B")                                        #               /     \
elif marks >= 50:                                           #             Yes      No
    print("Grade C")                                        #                   marks >=50 ?
else:                                                       #                    /     \
    print("Fail")                                           #                   Yes      No
print()                                                     #                   C      Fail


#   4. Nested if
#   Theory  :   An if statement inside another if statement.
#   Syntax
'''
if condition1:
    if condition2:
        statement
'''
#   Problem Statement                                                           Age >=18 ?
#   Problem :   Check voting eligibility.                               #           |
age = 20                                                                #          Yes
citizen = True                                                          #           |
if age >= 18:                                                           #       Citizen ?
    if citizen:                                                         #           |
        print("Eligible to Vote")                                       #          Yes
print()                                                                 #           |
                                                                        #       Eligible

#    5. Switch Case (Match-Case)    :   Python 3.10 introduced match-case.  :   It works like Switch Case in other languages.
#   Theory  :   Used when comparing one variable against many values.
#   Syntax: 
'''
match variable:
    case value1:
        statement
    case value2:
        statement
    case _:
        default statement
'''

#   Practical Example                           
#   Problem    :     Display day name.
day = 3                                                   #               day = 3
match day:                                                  #               day
    case 1:                                                #                 |
        print("Monday")                                 #             ----------------                 
    case 2:                                     #                     |   |   |      |
        print("Tuesday")                                #             1   2   3    Other
    case 3:                                         #                 |   |   |      |
        print("Wednesday")                           #               Mon Tue Wed Invalid
    case _:
        print("Invalid Day")


#   Comparison Table
#                   | Statement    | Conditions Checked | Use Case                 |
#                   | ------------ | ------------------ | ------------------------ |
#                   | if           | 1                  | Single decision          |
#                   | if-else      | 2                  | True/False choice        |
#                   | if-elif-else | Many               | Multiple choices         |
#                   | Nested if    | Multiple levels    | Dependent conditions     |
#                   | match-case   | Many fixed values  | Menu/day/month selection |


#   Example 1   :   Check Even or Odd
#   Problem Statement:  Given an integer n, determine whether it is even or odd.

n = 7
if n % 2 == 0:
    print("Even")
else:
    print("Odd")
print()

#   Example 2 : Find the Largest of Two Numbers
#   Problem Statement   :  Given two integers, print the larger number.

a = 10
b = 20
if a > b:
    print("a is greater")
else:
    print("b is greater")
print()

#   Example 3 :  Check Voting Eligibility
#   roblem Statement:   A person can vote if their age is 18 or above.

age = 21
if age >= 18:
    print("Eligible to Vote")
else:
    print("Not Eligible to Vote")
print()

#   Example 4 : Check Positive, Negative, or Zero
#   Problem Statement:  Given an integer, determine whether it is positive, negative, or zero
num = -5
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")
print()


#   Example 5 : 5. Find the Largest of Three Numbers
#Problem Statement: Given three integers, print the largest number.

a = 15
b = 8
c = 22

if a >= b and a >= c:
    print("a is greater")
elif b >= a and b >= c:
    print("b is greater")
else:
    print("c is greater")
