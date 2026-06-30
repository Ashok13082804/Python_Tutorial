#   These are the most commonly used collection data types in Python.

#           | Data Type  | Ordered | Mutable | Duplicate Allowed     |
#           | ---------- | ------- | ------- | --------------------- |
#           | List       | Yes     | Yes     | Yes                   |
#           | Tuple      | Yes     | No      | Yes                   |
#           | Set        | No      | Yes     | No                    |
#           | Dictionary | Yes     | Yes     | Keys: No, Values: Yes |
#           | String     | Yes     | No      | Yes                   |


#   1. LIST     :   A List is an ordered and mutable collection.

fruits = ["apple", "banana", "orange"]
print(fruits)

#   CRUD Operations

#   1. Create the list by complie time 
fruits = ["apple", "banana", "orange"]

#   2. Read or reterive   
print(fruits[0])
print(fruits[1])

#   3. Update  exchange the previous to new element
fruits[1] = "mango"
print(fruits)

#   4. Delete   :   delete the complete element from the list
del fruits[1]
print(fruits)

#   List Inbuilt Functions
#   1. append() :   add element at the end of the list
fruits = ["apple"]
fruits.append("banana")
print("add element in the last: ",fruits)

#   2. insert() : add element at the specific position of the list
fruits.insert(1, "orange")
print("insert the element in the specific position: ",fruits)

#   3. extend() : join the another list to list
fruits.extend(["mango", "grapes"])
print("join the another list to list: ",fruits)

#   4. remove() :  remove the specific element for the list
fruits.remove("orange")
print("remove specific element in the list: ",fruits)

#   5. pop() : remove element from specific position
fruits.pop()
print("remove element from specific position: ",fruits)

#   6. index() : find the index of the specific element
print("return the index of the particular element: ",fruits.index("banana"))

#   7. conunt() : count the particular element in the list 
nums = [1,1,2,3,1]
print("count the element in list: ",nums.count(1))

#   8. sort() : sort the element according to the ascending order
nums = [5,2,8,1]
nums.sort()
print("sort ascending order: ",nums)

#   9. sort(reverse=True) : sort in the decending order
nums = [5,2,8,1]
nums.sort(reverse=True)
print("sort in decending order: ",nums)

#   10. reverse() : reverse the entire element in the list
nums.reverse()
print("reverse the list: ",nums)

#   11. len() : used to find the length of the list
print("length the of list: ",len(nums))

#   12. clear() : clear all the elements in the list
nums.clear()
print("after clear all element: ",nums)


#   LIST PROBLEMS   
#   1. Find Maximum Element
#   Problem Statement   :   Find the largest number in a list without using max().
#   Idea    :   Traverse the list and keep updating the largest value.

#   Visualisation
#   5 2 8 1 9
#   largest=5
#   8 > 5 → largest=8
#   9 > 8 → largest=9

arr = [5, 2, 8, 1, 9]
largest = arr[0]
for i in arr:
    if i > largest:
        largest = i
print("Largest:", largest)

#   2. Count Even Numbers
#   Problem Statement   :   Count how many even numbers exist in a list.
#   Idea    :   Check each number using % 2 == 0.
arr = [1,2,3,4,5,6]
count = 0
for num in arr:
    if num % 2 == 0:
        count += 1
print("count even numbers: ",count)

#   3. Find Smallest Element
#   Problem Statement   :   Find minimum element in list.
#   Idea    :   Keep first element as minimum.

arr = [10, 45, 7, 89, 23]
smallest = arr[0]
for i in range(1, len(arr)):
    if arr[i] < smallest:
        smallest = arr[i]
print("smallest element in list: ",smallest)


#   4. Sum of Elements
#   Problem Statement   :   Find sum of all numbers.
#   Idea    :   Add every element into total.

arr = [1, 2, 3, 4, 5]
total = 0
for i in range(len(arr)):
    total += arr[i]
print("sum of all elements in list: ",total)

#   5. Reverse List (Without Slicing)
#   Problem Statement   :   Reverse a list manually.
#   Idea    :   Traverse from last index to first.
print("reverse the list: ",end=' ')
arr = [1,2,3,4,5]
for i in range(len(arr)-1, -1, -1):
    print(arr[i], end=" ")
print()

#   6. Search Element
#   Problem Statement   :   Find whether target exists.
#   Idea    :   Linear Search.
arr = [10,20,30,40]
target = 30
found = False
for i in range(len(arr)):
    if arr[i] == target:
        found = True
print("element found in the list: ",found)

#   7. Count Occurrences
#   Problem Statement   :   Count frequency of a number.
arr = [1,2,3,2,4,2]
target = 2
count = 0
for i in range(len(arr)):
    if arr[i] == target:
        count += 1
print("Count occurance of the target element: ",count)

#   8. Second Largest Element
#   Idea    :   Track largest and second largest.

arr = [10,50,20,80,60]
largest = arr[0]
second = arr[0]
for i in range(len(arr)):
    if arr[i] > largest:
        second = largest
        largest = arr[i]
    elif arr[i] > second and arr[i] != largest:
        second = arr[i]
print("Second largest element in list: ",second)

#   9. Remove Duplicates
#   Idea    :   Store unique elements manually.

arr = [1,2,2,3,4,4,5]
result = []
for i in range(len(arr)):
    found = False
    for j in range(len(result)):
        if arr[i] == result[j]:
            found = True
    if found == False:
        result.append(arr[i])
print("after all the duplicates are removed: ",result)

#   10. Sort List (Bubble Sort)
#   Idea    :   Compare adjacent elements.
arr = [5,4,3,2,1]
n = len(arr)
for i in range(n):
    for j in range(n-1-i):
        if arr[j] > arr[j+1]:
            temp = arr[j]
            arr[j] = arr[j+1]
            arr[j+1] = temp
print("after sorting the array: ",arr)