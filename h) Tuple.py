#   These are the most commonly used collection data types in Python.

#           | Data Type  | Ordered | Mutable | Duplicate Allowed     |
#           | ---------- | ------- | ------- | --------------------- |
#           | List       | Yes     | Yes     | Yes                   |
#           | Tuple      | Yes     | No      | Yes                   |
#           | Set        | No      | Yes     | No                    |
#           | Dictionary | Yes     | Yes     | Keys: No, Values: Yes |
#           | String     | Yes     | No      | Yes                   |

#   2. TUPLE    :   Tuple is ordered and immutable.
numbers = (10,20,30)
print(numbers)

#   CRUD Operations

#   1. create
numbers = (10,20,30)

#   2. Read or retreive
print(numbers[0])

#   3. update
#   not possible it give error 

#   4. Delete
del numbers

#   Tuple Inbuilt Functions
#   count() :   count the number of elements in the tuple
t = (1,2,2,3,2)
print("count of the particular element in the tuple",t.count(2))

#   len()   :   length of the tuple
print("length of the tuple: ",len(t))

#   index() : return index of the particuar element of the list
t = (10,20,30)
print("print the index of particular element in the tuple: ",t.index(20))

#   max()   :   print the maximum element in the list
print("maximum element in tuple: ",max(t))

#   min() : print the minimum element in the list
print("minimum element in tuple: ",min(t))

#   sum() : print the sum of all the element in the list
print("sum of all element in the tuple: ",sum(t))

#   1.  Count Elements
#   Problem Statement   :   Find number of elements in tuple.
t = (10,20,30,40)
count = 0
for x in t:
    count += 1
print("count the element in tuple: ",count)

#   2. Sum Tuple Elements   :   adding all the element in the tuple
t = (1,2,3,4,5)
total = 0
for x in t:
    total += x
print("sum of all element in tuple: ",total)

#   3.  Largest element in tuple : return maximum element in the tuple
t = (10,50,30)
largest = t[0]
for x in t:
    if x > largest:
        largest = x
print("largest element in the tuple: ",largest)

#   4.  Search element : search particular element in the tuple
t = (1,2,3,4)
target = 3
found = False
for x in t:
    if x == target:
        found = True
print("the target element present in the tuple: ",found)

#   5. Count even numbers : count even numebers in the tuple
t = (1,2,4,6,7)
count = 0
for x in t:
    if x % 2 == 0:
        count += 1
print("count even numbers in the tuple: ",count)

