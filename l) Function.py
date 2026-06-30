#   FUNCTIONS IN PYTHON
#   Definition  :   A Function is a reusable block of code that performs a specific task. Instead of writing the same code multiple times, we write it once inside a 
#                   function and call it whenever needed.
#   Syntax
def fun():    #  function with name fun
    print("Hello")

fun()   #   function call

#   Why Functions?
#   Without Functions   :   we need print statement 3 times manually it takes long time more code.
print("Hello")      
print("Hello")
print("Hello")


#   With Function       :   but in fucntion we need to create a function and call the function for n times
def greet():            #function 
    print("Hello")

greet()     #   function calls
greet()
greet()
#       Code becomes reusable and shorter.

#   Types of Functions
#   1. Built-in Functions   :   Already provided by Python.
#   Examples:   
'''
print()
len()
input()     
range()
'''

#   2. User Defined Functions   :   Created by user by manually.

def add():          #  function name 
    print(10+20)

add()               #   function call

#   Note: the function name and function call name should be same or else it shows error
#   Core Definitions
#   1)  Parameter: The placeholder variable declared within the parentheses of a function definition. 
#                  It outlines what kind of data the function expects to receive.

#   2)  Argument: The actual, concrete value passed to the function when it is invoked. 
#                 It replaces the parameter during that specific execution.

#   3)  Return Value: The final data output sent from the completed function back to the code statement that called it. 
#                     If no explicit value is sent, languages typically assign a void, None, or undefined status

#   Types Based on Arguments and Return Values
#   1. No Argument No Return    :   The function operates entirely in isolation without needing external input data, 
#                                   and it directly carries out its task without reporting a final answer back to the script

print()
print("no arguments and no return values")
def greet():
    print("Hello")

greet()     #   no arguments and no return values


#   2. With Argument No Return  :   The function receives external input variables to perform tasks that adapt dynamically,
#                              but it finishes its execution without returning a computed result directly back to the caller

print()
print("with arguments and no return values")
def greet(name):
    print(name)

greet("Ashok")      #   A argument is passed and the no return value


#   3. No Argument With Return  :   The function does not require external variables to run, but it generates, calculates, or 
#                                   fetches a data piece that it hands back to the program execution loop.

print()
print("no arguments and with return values")
def value():
    return 100

x = value()
print(x)            #   No argument and with return value


#   4. With Argument With Return :   The most flexible and modular type; it accepts raw information variables, manipulates or 
#                                    computes them internally, and sends the newly processed product back out to be stored or 
#                                    used immediately by another operation.

print()
print("with arguments and with return values")
def add(a,b):
    return a+b

print(add(10,20))   #   with argument and with return value

#   Advantages of Functions
#       1. Code Reusability     :   Write once use many times.
#       2. Easy Maintenance     :   Modify in one place.
#       3. Less Code            :   Reduces duplication.
#       4. Better Readability   :   Program becomes organized.
#       5. Easy Debugging       :   Errors can be isolated.

#   Disadvantages of Functions
#       1. Function Calls Consume Memory        :   Every call creates stack frame.
#       2. Too Many Functions                   :   Can make program harder to follow.
#       3. Slight Execution Overhead            :   Function calls take time.

#   Function visualisation
#   main()  -->     add(10,20)     -->      return 30       -->     main()

#   10 FUNCTION PROBLEMS

#   1. Find Sum of Two Numbers
#   Problem Statement   :   Create a function that returns sum of two numbers.
#   Idea    :   Receive two values and return addition.

def add(a,b):
    return a+b

print("sum of two numbers: ",add(10,20))

#   2. Find Largest Number
#   Problem Statement   :   Find larger among two numbers.
#   Idea    :   Compare and return bigger number.

def largest(a,b):
    if a>b:
        return a
    return b
print("find the largest number: ",largest(10,20))


#   3. Check Even or Odd
#   Problem Statement   :   Determine whether number is even or odd.
#   Idea    :   Check remainder when divided by 2.

def check(n):
    if n%2==0:
        return "Even"
    return "Odd"

print("check weather the number is even or odd: ",check(15))

#   4. Square of Number
#   Problem Statement   :   Return square of given number.
#   Idea    :   Multiply number by itself.
def square(n):
    return n*n

print("Square of the number: ",square(5))

#   5. Factorial Using Function
#   Problem Statement   :   Find factorial using function.
#   Idea    :   Loop from 1 to n.

def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    return fact

print("Factorial of the number: ",factorial(5))

#   6. Count Digits
#   Problem Statement   :   Count digits in a number.
#   Idea    :   Repeatedly divide by 10.

def count_digits(n):
    count=0
    while n>0:
        count+=1
        n//=10
    return count

print("Count the digit in the number: ",count_digits(12345))

#   7. Reverse Number
#   Problem Statement   :   Reverse given number.
#   Idea    :   Extract digits one by one.

def reverse(n):
    rev=0
    while n>0:
        digit=n%10
        rev=rev*10+digit
        n//=10
    return rev

print("Reverse the number: ",reverse(1234))

#   8. Check Prime Number
#   Problem Statement   :   Determine whether number is prime.
#   Idea    :   Count divisors.

def prime(n):
    count=0
    for i in range(1,n+1):
        if n%i==0:
            count+=1
    return count==2

print("prime number or not: ",prime(7))

#   9. Sum of List Elements
#   Problem Statement   :   Return sum of list.
#   Idea    :   Traverse list and add.

def list_sum(arr):
    total=0
    for i in range(len(arr)):
        total+=arr[i]
    return total

print("Sum of all elements in list: ",list_sum([1,2,3,4]))


#   10. Find Maximum in List
#   Problem Statement   :   Return largest element.
#   Idea    :   Maintain maximum.

def maximum(arr):
    maxi=arr[0]
    for i in range(1,len(arr)):
        if arr[i]>maxi:
            maxi=arr[i]
    return maxi

print("maximum element in the array: ",maximum([10,50,20,80]))

