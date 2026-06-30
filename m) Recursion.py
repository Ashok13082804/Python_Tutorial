#   RECURSION
#   Definition  :   A function calling itself repeatedly until a stopping condition is reached is called Recursion.
#   Syntax

def fun():
    fun()       #   fuction call itself is called recursion

#   This causes infinite recursion.
#   Correct version:

print("1 ot n")
def fun(n):
    if n==0:
        return
    print(n)
    fun(n-1)
fun(5)

#   Components of Recursion
#   1. Base Case    :   Stops recursion.
'''
if n==0:
    return
'''

#   2. Recursive Call   :   Function calls itself.
'''
fun(n-1)
'''

#   Recursion Visualization
#   fun(3)  ->  fun(2)  ->  fun(1)  ->  fun(0)
#   STOP    :   Then returns back.      fun(0)  -> fun(1)   ->  fun(2)  ->  fun(3)

#   Types Recursion

#   1. Direct Recursion     :   Function calls itself.
'''
def fun(n):
    fun(n-1)
'''

#   2. Indirect Recursion   :   Function A calls B and B calls A.
'''
def A():
    B()

def B():
    A()
'''

#   3. Tail Recursion   :   Recursive call is last statement.
'''
def fun(n):
    if n==0:
        return

    fun(n-1)
'''

#   4. Head Recursion   :   Recursive call occurs first.
'''
def fun(n):
    if n==0:
        return

    fun(n-1)
    print(n)
'''

#   5. Tree Recursion   :   Function calls itself multiple times.
'''
def fun(n):
    if n==0:
        return

    fun(n-1)
    fun(n-1)
'''

#   Advantages of Recursion
#       1.  Simple Code                 :   Many problems become shorter.
#       2.  Good for Trees and Graphs   :   Natural representation. 
#       3.  Easy Divide and Conquer     :   Merge Sort, Quick Sort.
#       4.  Mathematical Problems       :   Factorial, Fibonacci.

#   Disadvantages of Recursion
#       1.  More Memory         :   Uses function call stack.
#       2.  Slower              :   Many function calls.
#       3.  Stack Overflow      :   Deep recursion may crash.
#       4.  Hard to Debug       :   Tracing calls is difficult.

#   10 RECURSION PROBLEMS

#   1. Print 1 to N
#   Idea    :   Print after recursive call.

print("1 to N")
def fun(n):
    if n==0:
        return

    fun(n-1)
    print(n)

fun(5)


#   2. Print N to 1
#   Idea    :   Print before recursive call.
print("N to 1")
def reverse_print(n):
    if n==0:
        return

    print(n)
    reverse_print(n-1)

reverse_print(5)


#   3. Sum of First N Numbers   
#   Idea    :   n + sum(n-1)
def summation(n):
    if n==0:
        return 0

    return n+summation(n-1)

print("Sum first n natural number: ",summation(5))


#   4. Factorial
#   Idea    :   n × factorial(n−1)

def factorial(n):
    if n==0:
        return 1

    return n*factorial(n-1)

print("Factorial of number: ",factorial(5))


#   5. Power Function
#   Idea    :   a × power(a,n−1)
def power(a,n):

    if n==0:
        return 1

    return a*power(a,n-1)

print("Power of two numbers: ",power(2,5))


#   6. Count Digits
#   Idea    :   Remove one digit each call.

def count_digits(n):
    if n==0:
        return 0

    return 1+count_digits(n//10)

print("count the number of digits: ",count_digits(12345))


#   7. Reverse Number
#   Problem Statement   :   Reverse number recursively.
#   Idea    :   Process one digit at a time.

def reverse(n,rev=0):
    if n==0:
        return rev

    return reverse(n//10,rev*10+n%10)

print("Reverse the number: ",reverse(1234))


#   8. Fibonacci Number 
#   Idea    :   F(n)=F(n−1)+F(n−2)

def fib(n):
    if n<=1:
        return n

    return fib(n-1)+fib(n-2)

print("Fibonacci number: ",fib(6))


#   9. Sum of Array
#   Idea    :   Current element + remaining array.

def array_sum(arr,n):
    if n==0:
        return 0

    return arr[n-1]+array_sum(arr,n-1)

arr=[1,2,3,4]
print("function array sum: ",array_sum(arr,len(arr)))


#   10. Binary Search
#   Problem Statement   :   Search element recursively.
#   Idea    :   Divide array into halves.

def binary(arr,left,right,target):

    if left>right:
        return -1

    mid=(left+right)//2

    if arr[mid]==target:
        return mid

    if target<arr[mid]:
        return binary(arr,left,mid-1,target)

    return binary(arr,mid+1,right,target)

arr=[10,20,30,40,50]
print("Binary search if element is present in array: ",binary(arr,0,len(arr)-1,40))
