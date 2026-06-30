#   Multithreading  :Python is a concurrency technique that allows a program to execute multiple parts of its code concurrently.
#   1. Types of Threads in PythonPython primarily categorizes threads into two types:
#       Regular Threads (Non-Daemon): The default type. The Python program waits for all non-daemon threads to finish their execution before terminating the script.
#       Daemon Threads: Background threads that run continuously but do not prevent the program from exiting.
#       If the main program finishes, all running daemon threads are automatically killed.

#   2. Built-in Modules for MultithreadingPython handles threads using primarily two built-in modules:
#       threading module: The foundational module that gives low-level controls to create, start, join, and lock threads.
#       concurrent.futures module: Provides a higher-level, easier-to-read interface using a thread pool (ThreadPoolExecutor).

#   3. Practical Example: Using the threading ModuleThis example shows how to run 3 I/O-bound tasks concurrently. 
#      Because threads take turns while waiting, all three complete in a fraction of the time it would take to run them 
#      sequentially.

print("Multithreading: ")
import threading
import time

def walk_dog(name):
    print(f"Started walking {name}...")
    time.sleep(5)  # Simulating an I/O wait (e.g., network or file read)
    print(f"Finished walking {name}!")

def feed_cat():
    print("Feeding the cat...")
    time.sleep(2)
    print("Cat is fed!")

def water_plants():
    print("Starting to water plants...")
    time.sleep(3)
    print("Plants are watered!")

# Create threads
t1 = threading.Thread(target=walk_dog, args=("Buster",))
t2 = threading.Thread(target=feed_cat)
t3 = threading.Thread(target=water_plants)

# Start threads concurrently
t1.start()
t2.start()
t3.start()

# Wait for all threads to complete before moving on
t1.join()
t2.join()
t3.join()

print("All morning chores are complete!")
print()

#   4. Practical Example: Using ThreadPoolExecutorFor larger workflows or many repetitive tasks, a thread pool manages worker
#                         threads automatically without manual creation

print("thread: ")
import concurrent.futures
import time

def download_file(file_name):
    print(f"Downloading {file_name}...")
    time.sleep(2)
    return f"{file_name} downloaded"

files = ["data1.csv", "data2.csv", "data3.csv"]

# Creates a pool of 2 worker threads to process the list
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as executor:
    # map automatically assigns the tasks to available threads
    results = executor.map(download_file, files)
    
    for result in results:
        print(result)
print()
