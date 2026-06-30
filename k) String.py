#   These are the most commonly used collection data types in Python.

#           | Data Type  | Ordered | Mutable | Duplicate Allowed     |
#           | ---------- | ------- | ------- | --------------------- |
#           | List       | Yes     | Yes     | Yes                   |
#           | Tuple      | Yes     | No      | Yes                   |
#           | Set        | No      | Yes     | No                    |
#           | Dictionary | Yes     | Yes     | Keys: No, Values: Yes |
#           | String     | Yes     | No      | Yes                   |


#   5. STRING   :   String is a sequence of characters.
name = "Python"
print("string: ",name)

#   CRUD operation
#   Create
name = "Python"

#   Read and retreive
print("print element at index 1: ",name[0])

#   update  :
#   not possible
#   alternate
name = "J" + name[1:]
print("after updating: ",name)

#   Delete
del name

#   String Inbuilt Functions
#   upper() : convert lowercase to uppercase
name = "python"
print("after converting lower to upper case: ",name.upper())

#   lower() : convert uppercase to lower case
name = "PYTHON"
print("after converting upper to lower case: ",name.lower())

#  Captalise() : convert first letter in string to upper case
print("convert first letter in string to upper case: ",end=' ')
print("python".capitalize())

#   title()     : convert the first letter to capitalise   
print("convert the first letter to capitalise: ",end=' ')
print("hello world".title())

#   strip()     :   it used to remove the special character in the string
text = "  hello  "
print("it used to remove the special character in the string: ",text.strip())

#   replace()   :   it replace the letters in string
print("it replace the letters in string: ",end=' ')
print("hello".replace("h","H"))

#   split()     :   split the words by the special character
print("split the words by the special character: ",end=' ')
print("a,b,c".split(","))

#   join() : used to convert list to string
words = ["I","Love","Python"]
print("used to convert list to string: ",end=' ')
print(" ".join(words))

#   find()  :   find the index of the element
print("find the index of the element: ",end=' ')
print("python".find("t"))

#   startswith()    :   check the pattern present in the string startwith
print("check the pattern present in the string: ",end=' ')
print("python".startswith("py"))

#   endswith()  :   check the pattern present in the string on last
print("check the pattern present in the string on last: ",end=' ')
print("python".endswith("on"))

#   isalpha()   :   check the element in string are alphabets
print("check the element in string are alphabets: ",end=' ')
print("Python".isalpha())

#   isdigit()   :   check the element in string are digit
print("check the element in string are digits: ",end=' ')
print("Python".isdigit())

#   isalnum()   :   check the element in string are digit and alphabets
print("check the element in string are digits and alphabets: ",end=' ')
print("Python".isalnum())

#   1.  Count Character : it used to count character in the string

s = "python"
count = 0
for ch in s:
    count += 1
print("count the character: ",count)

#   2.  Count vowel in the string

s = "education"
count = 0
for ch in s:
    if ch in 'aeiou':
        count += 1
print("count vowel in string: ",count)

#   3.  Count the digit in the string  

s = "ab12cd34"
count = 0
for ch in s:
    if ch >= '0' and ch <= '9':
        count += 1
print("Count the digit in the string: ",count)

#   4.  reverse the string 
s = "python"
print("reverse the string: ",end=' ')
for i in range(len(s)-1, -1, -1):
    print(s[i], end="")
print()

#   5.  Check string is palindrome : 
s = "madam"
left = 0
right = len(s) - 1
palindrome = True
while left < right:
    if s[left] != s[right]:
        palindrome = False
        break
    left += 1
    right -= 1

print("the String is palindrome or not: ",palindrome)

#   6. count the uppercase in the string
s = "PyTHon"
count = 0
for ch in s:
    if ch >= 'A' and ch <= 'Z':
        count += 1
print("Count the uppercase in the string: ",count)

#   7. Count the words in string

s = "I Love Python"
count = 1
for ch in s:
    if ch == ' ':
        count += 1
print("count the words in string: ",count)

#   8.  Count the frequency of the character

s = "banana"
target = 'a'
count = 0
for ch in s:
    if ch == target:
        count += 1
print("Frequency of target character in string: ",count)

#   9.  Find first non-repeating character
s = "aabbcde"
print("Find first non-repeating character: ",end=' ')
for i in range(len(s)):
    count = 0
    for j in range(len(s)):
        if s[i] == s[j]:
            count += 1
    if count == 1:
        print(s[i])
        break
print()

#   10. Check anagram
s1 = "listen"
s2 = "silent"
if len(s1) != len(s2):
    print("Not Anagram")
else:
    anagram = True
    for i in range(len(s1)):
        count1 = 0
        count2 = 0
        for j in range(len(s1)):
            if s1[i] == s1[j]:
                count1 += 1
        for k in range(len(s2)):
            if s1[i] == s2[k]:
                count2 += 1
        if count1 != count2:
            anagram = False
            break
    if anagram:
        print("the two string are Anagram")
    else:
        print("the two string are Not Anagram")