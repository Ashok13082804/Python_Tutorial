#   6. Input and Output :   input is the data passed into a program for processing, 
#                           while output is the data that the program displays or sends out after execution

#   Input:
name = input("Enter Name: ")

#   Output:
print(name)

#   integer Input:
age = int(input("Enter Age: "))  

#   Float Input:
salary = float(input("Enter salary: "))  

#   Boolean Input:
jobless = bool(input("Enter you are jobless True or False: "))  

#   String Input:
Student_name = input("enter Student_name: ")


#Type Conversion: the process of changing a value from one data type to another (e.g., converting a text string into a number).   

#   Type Conversion string to integer using int()
a = "10"
b = int(a)
print(a)       #    a is String
print(b)        #   b is integer
print()     #   skip the next line    

#   Type conversion integer to string using str()
a=10
b=str(a)
print(a)        #    a is integer
print(b)        #    b is String
print()

#   type Coneversion string to float using float()
a='10.5'
b=float(a)
print(a)           #    a is string
print(b)            #   b is float
print()

#   Type Conversion string to bool using bool()
a='True'
b=bool(a)
print(a)        #   a is string
print(b)        #   b is boolean
print()