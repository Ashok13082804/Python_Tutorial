#   These are the most commonly used collection data types in Python.

#           | Data Type  | Ordered | Mutable | Duplicate Allowed     |
#           | ---------- | ------- | ------- | --------------------- |
#           | List       | Yes     | Yes     | Yes                   |
#           | Tuple      | Yes     | No      | Yes                   |
#           | Set        | No      | Yes     | No                    |
#           | Dictionary | Yes     | Yes     | Keys: No, Values: Yes |
#           | String     | Yes     | No      | Yes                   |

#   3.  Sets    :   Set is unordered and does not allow duplicates.
s = {10,20,30}
print(s)

#   CRUD Operations
#   1.  Create:
s = {10,20,30}

#   2.  Read or Retrieve:
for i in s:
    print(i)

#   3.  Update or add using add():
s.add(40)
print(s)

#   4.  delete using remove():
s.remove(20)
print(s)

#   Set Inbuilt Functions
#   add()  :    add element in the set at end
s.add(50)

#   remove()    :   remove element from the set
s.remove(10)

#   discard()   :   remove a particular element in the set
s.discard(50)

#   pop() : remove the last element in the set
s.pop()

#   clear() : remove all the element from the set
s.clear()

#   union() or | : return all value from set a and set b
a = {1,2,3}
b = {3,4,5}
print("union of set a and set b: ",a.union(b))
print("union of set a and set b: ",a|b)

#   intersection() or & : return common values from set a and set b
print("intersection of set a and set b: ",a.intersection(b))
print("intersection of set a and set b: ",a&b)

#   differenece() or - :    return difference
print("difference of set a and set b: ",a.difference(b))
print("difference of set b and set a: ",b-a)

#   symmeteric_difference or ^ : return the symmeteric difference
print("symmeteric difference of set a and set b: ",a.symmetric_difference(b))
print("symmeteric difference of set b and set a: ",b^a)

#   1.  Count element in set : count the number of element in set
s = {1,2,3,4}
count = 0
for x in s:
    count += 1
print("count the number of element in set: ",count)

#   2.  sum element : return sum of all the element in the set
s = {1,2,3,4}
total = 0
for x in s:
    total += x
print("sum of all element in set",total)

#   3.  maximum element : print the maximum element in the set
s = {5,8,2,10}
first = True
for x in s:
    if first:
        largest = x
        first = False
    elif x > largest:
        largest = x
print("maximum element in the set: ",largest)

#   4.  count odd numbers : count odd numbers in the set:
s = {1,2,3,4,5}
count = 0
for x in s:
    if x % 2 != 0:
        count += 1
print("count odd numbers in set: ",count)

#   5.  Search element : search element in the set
s = {10,20,30,40}
target = 30
found = False
for x in s:
    if x == target:
        found = True
print("target element in the set: ",found)



