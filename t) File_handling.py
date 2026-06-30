'''
#   File Handling in Python     :   don't run any program jst 
#   What is File Handling?  :   File Handling is the process of creating, reading, writing, updating, and deleting 
#                               files using Python.
#                               Files are used to store data permanently because variables lose their data when 
#                               the program stops.
#   Real-Life Example#
#       1.  Student Records
#       2.  Employee Database
#       3.  Bank Transactions
#       4.  Log Files
#       5.  Configuration Files

#   Why File Handling?
#   Advantages
#       1.  Permanent Data Storage
#       2.  Easy Data Retrieval
#       3.  Data Sharing
#       4.  Large Data Storage
#       5.  Data Backup

#   Disadvantages
#       1.  Slower than RAM
#       2.  File Corruption Risk
#       3.  Security Issues
#       4.  Permission Errors

#   Types of Files
#       1. Text File    :   Stores data as characters.
#       Examples:   student.txt,    data.csv,       notes.txt
#       Content:    Ashok   21      CSE

#       2. Binary File  :   Stores data in binary format (0 and 1).
#       Examples:   image.jpg,  video.mp4,  audio.mp3

#       | Operation | Meaning     |
#       | --------- | ----------- |
#       | Create    | Create File |
#       | Read      | Read File   |
#       | Update    | Modify File |
#       | Delete    | Remove File |

#   open() Function :   Used to open a file.
#   Syntax
'''
file_object = open("filename", "mode")
'''

#Example:

#   file = open("sample.txt", "r")

#               | Mode | Meaning       |
#               | ---- | ------------- |
#               | r    | Read          |
#               | w    | Write         |
#               | a    | Append        |
#               | x    | Create        |
#               | r+   | Read + Write  |
#               | w+   | Write + Read  |
#               | a+   | Append + Read |
#               | rb   | Read Binary   |
#               | wb   | Write Binary  |
#               | ab   | Append Binary |

#   1. Read Mode (r)    :   Reads file contents.
#   Example :   File Content:       Hello Python    Welcome
#   Code:
print("file open: ")
file = open("sample.txt", "r")
data = file.read()
print(data)
file.close()  
print()      #   Output:     Hello Python    Welcome


#   2. Write Mode (w)   :   Creates a file if not exists.
#   If file exists, old data is deleted.
print("File Open: ")
file = open("sample.txt", "w")
file.write("Hello Python")
file.close()
print()
#   File Content    :   Hello Python


#   3. Append Mode (a)  :   Adds data at end.
print("add data to file: ")
file = open("sample.txt", "a")
file.write("\nWelcome")
file.close()
print()     
#   File Content    :   Hello Python    Welcome

#   4. Create Mode (x)  :   Creates a new file.
print("Create a file")
file = open("newfile.txt", "x")
file.close()
#   If file exists  :   FileExistsError

#   Reading Methods
#   read()  :   Reads entire file.
print("reading methods: ")
file = open("sample.txt", "r")
data = file.read()
print(data)
file.close()
print()

#   readline()  :   Reads one line.
print("read one line in file: ")
file = open("sample.txt", "r")
print(file.readline())
file.close()
print()
#   Output  :   Hello Python

#   readlines() :   Reads all lines into a list.
print("read all lines in file: ")
file = open("sample.txt", "r")
lines = file.readlines()
print(lines)
file.close()
print()
#   Output  :   ['Hello Python\n', 'Welcome']

#   Writing Methods
#   write()     :   Writes a string.
print("write methods for file: ")
file = open("sample.txt", "w")
file.write("Python")
file.close()

#   writelines()    :   Writes multiple lines.
print("write the numeber of lines: ")
file = open("sample.txt", "w")
data = [
    "Ashok\n",
    "Kumar\n",
    "Python\n"
]
file.writelines(data)
file.close()

#   Closing a File  :   Always close files.
file.close()
#   Reason  :   Saves memory    Prevents corruption     Releases resources  with Statement
#   Automatically closes the file.
#   Syntax
print("Closing file: ")
with open("sample.txt", "r") as file:
    data = file.read()

#   Example
with open("sample.txt", "r") as file:
    print(file.read())
print()

#   No need:
file.close()
print()

#   File Pointer Operations
#   tell()  :   Returns current position.
print("return correct position: ")
file = open("sample.txt", "r")
print(file.tell())
file.read(5)
print(file.tell())
file.close()
print()
#   Output: 0   5

#   seek()  :   Moves pointer.
print("Move Pointers: ")
file = open("sample.txt", "r")
file.seek(6)
print(file.read())
file.close()
print()


#   Update File :   Read and Write together.
print("update the file: ")
file = open("sample.txt", "r+")
data = file.read()
file.write("\nNew Data")
file.close()
print()

#   Delete File :   Using os module.
import os
os.remove("sample.txt")     #   Check File Exists
import os
print("Checking file exist: ")
if os.path.exists("sample.txt"):
    print("File Exists")
else:
    print("File Not Found")     

#   Rename File
print("Rename the file: ")
import os
os.rename("old.txt", "new.txt")


#   Binary File Handling    :   Writing Binary Data
print("Binary file handling: ")
file = open("data.bin", "wb")
file.write(b"Python")
file.close()
print()

#   Reading Binary Data
print("Reading Binary file: ")
file = open("data.bin", "rb")
data = file.read()
print(data)
file.close()
print()

#   Output: b'Python'

'''