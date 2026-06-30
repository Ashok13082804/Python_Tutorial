#   Looping Statements in Python    :A loop is used to execute a block of code repeatedly until a condition is satisfied.
#   Why Loops?  Without loops:
print("Hello")
print("Hello")
print("Hello")      #   we have to write the hello world n times uisng the print function
print("Hello")
print("Hello")


#   with loops:     
for i in range(5):              #   This reduces code repetition.            
    print("Hello")

#   Types of Loops in Python
#           1) for Loop
#           2)  while Loop
#           3)  Nested Loops
#           4)  Loop Control Statements
#                       i)      break
#                       ii)     continue
#                       iii)    pass


#   1. for Loop
#   Theory  :   A for loop is used when we know how many times we want to repeat.
#   Syntax


'''
for variable (i) in range(start,end):  start=1 and end=6
    statements print(i)                  it print       1 2 3 4 5           #not 6
'''
#   visualisation
#   i = 1 → print 1
#   i = 2 → print 2
#   i = 3 → print 3
#   i = 4 → print 4
#   i = 5 → print 5
#   Stop

#   Example :   Print numbers from 1 to 5.

print("for loop")
for i in range(1, 6):
    print(i)
print()

#   2. while Loop
#   Theory  :   A while loop runs as long as the condition remains True.
#   Syntax
'''
while condition:
    statements
'''
#               i=1
#               |
#               i<=5 ? Yes
#               |
#               Print 1
#               i=2
#               |
#               i<=5 ? Yes  
#               |
#               Print 2
#              ...
#               |
#               i=6
#               |
#               i<=5 ? No
#               Stop
print("while loop")
i = 1
while i <= 5:
    print(i)
    i += 1
print()

#   Difference Between for loop and while loop
#           | for                        | while                        |
#           | -------------------------- | ---------------------------- |
#           | Number of iterations known | Number of iterations unknown |
#           | Simpler                    | More flexible                |
#           | Uses sequence/range        | Uses condition               |


#   3. Nested Loops
#   Theory  :   A loop inside another loop.
#   Example
print("Nested loops")
for i in range(3):
    for j in range(3):
        print(i, j)
print()
#   visualisation
'''
i=0
  j=0
  j=1
  j=2

i=1
  j=0
  j=1
  j=2

i=2
  j=0
  j=1
  j=
'''


#   4. break Statement
#   Theory  :   Stops the loop immediately.
print("breal statement")
for i in range(1, 11):
    if i == 5:
        break
    print(i)
print()


#   5. continue Statement
#   Theory  :   Skips the current iteration.
print("continue statement")
for i in range(1, 6):
    if i == 3:
        continue
    print(i)
print()

#   6. pass Statement
#   Theory  :   Does nothing , Used as a placeholder.
#   Example
for i in range(5):
    pass

#   Example 1 :  Print Numbers from 1 to N
#   Problem Statement   :   Given N, print numbers from 1 to N.
n = 5
for i in range(1, n + 1):
    print(i)
print()

#   Example 2 :  Sum of First N Numbers
#   Problem Statement   :   Find the sum of first N natural numbers.
#   visualisation

'''
sum=0
sum=0+1=1
sum=1+2=3
sum=3+3=6
sum=6+4=10
sum=10+5=15
'''

n = 5
total = 0
for i in range(1, n + 1):
    total += i
print(total)
print()

#   Example 3 : Problem Statement   :   Count the number of digits in a number.
#   visualisation
#   12345
#   1234
#   123
#   12
#   1
#   0

num = 12345
count = 0
while num > 0:
    count += 1
    num //= 10
print(count)
print()



#   Example 4 :  Reverse a Number
#   Problem Statement   :   Reverse a given integer.

#   Visualization
#   1234

#   4
#   43
#   432
#   4321

num = 1234
rev = 0
while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num //= 10
print(rev)
print()

#   Example 5 : Multiplication Table
#   Problem Statement   :   Print the multiplication table of a number.

#   visualisation
#   5 x 1 = 5
#   5 x 2 = 10
#   ...
#   5 x 10 = 50

n = 5
for i in range(1, 11):
    print(n, "x", i, "=", n * i)
print()