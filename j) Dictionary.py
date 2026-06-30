#   These are the most commonly used collection data types in Python.

#           | Data Type  | Ordered | Mutable | Duplicate Allowed     |
#           | ---------- | ------- | ------- | --------------------- |
#           | List       | Yes     | Yes     | Yes                   |
#           | Tuple      | Yes     | No      | Yes                   |
#           | Set        | No      | Yes     | No                    |
#           | Dictionary | Yes     | Yes     | Keys: No, Values: Yes |
#           | String     | Yes     | No      | Yes                   |

#   4. DICTIONARY   :   Dictionary stores data as Key-Value pairs.

student = {
    "name":"Ashok",
    "age":21
}

#   CRUD operation:
#   Create : 
student = {
    "name":"Ashok",
    "age":21
}

#   Read or Retreive
print("name of student: ",student["name"])
print("age of student: ",student['age'])

#   Update
student["age"] = 22
print(student)

#   Delete
del student["age"]
print("after deleting the age: ",student)

#   Dictionary Inbuilt Functions
#   keys()
print("keys in the dictionary: ",student.keys())

#   values()
print("values in the dictionary: ",student.values())

#   items()
print("items in dictionary as key-value pair: ",student.items())

#   get() : 
print("get the value from the key: ",student.get("name"))

#   update() : add key and value in dictionary or change value in the dictionary 
student.update({"city":"Chennai"})
print("after updating the dictionary: ",student)

#   pop() : remove the key and value from the dictionary
student.pop("city")
print("after removing the element: ",student)

#   popitem()   :   remove all the element from the dictionary
student.popitem()
print("remove all the element in the dictionary: ",student)

#   clear() :   remove all the element
student.clear()
print("remove all the element in the dictionary: ",student)

#   1. Print Keys
#   Problem Statement   :   Display all keys.

d = {
    "a":10,
    "b":20,
    "c":30
}
print("all the key in dictionary:",end=' ')
for key in d:
    print(key,end=' ')
print()

#   2.  sum of all values in dictionary
d = {
    "a":10,
    "b":20,
    "c":30
}
total = 0
for key in d:
    total += d[key]
print("sum of all element in values: ",total)

#   3.  find largest value in dictionary
d = {
    "a":50,
    "b":100,
    "c":30
}
largest = None
for key in d:
    if largest is None:
        largest = d[key]
    elif d[key] > largest:
        largest = d[key]
print("largest value in the dictionary: ",largest)

#   4.  Search key
d = {
    "name":"Ashok",
    "age":21
}
target = "age"
found = False
for key in d:
    if key == target:
        found = True
print("search target element in the dictionary: ",found)

#   5. count items in dictionary:
d = {
    "a":1,
    "b":2,
    "c":3
}
count = 0
for key in d:
    count += 1
print("count items in the dictionary: ",count)
