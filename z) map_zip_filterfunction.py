#   1. The map() FunctionDefinition     :   Transforms a collection by applying a specified function to every individual 
#                                           item in the iterable.
#   Blueprint: map(function, iterable)

print("Map function in python: ")
def double(x):                                  # Function to double a number
    return x * 2
numbers = [1, 2, 3, 4]                          # Implementation
mapped_result = map(double, numbers)            # Convert iterator to list to view results
print(list(mapped_result))                      # Output: [2, 4, 6, 8]
print()


#   2. The filter() FunctionDefinition  :   Extracts elements from a collection based on whether they satisfy a given 
#                                           conditional test (predicate function).
#   Blueprint: filter(predicate_function, iterable)

# Function that returns True if a number is even
print("filter function in python: ")
def is_even(x):
    return x % 2 == 0
numbers = [1, 2, 3, 4, 5, 6]                    # Implementation
filtered_result = filter(is_even, numbers)      # Convert iterator to list to view results
print(list(filtered_result))                    # Output: [2, 4, 6]
print()

#   3. The zip() FunctionDefinition     :   Aggregates elements from two or more iterables side-by-side, pairing corresponding 
#                                           elements up into tuples until the shortest iterable runs out.
#  Blueprint: zip(iterable1, iterable2, ...)

print("Zip function in python: ")
names = ["Alice", "Bob", "Charlie"]
scores = [85, 92, 78]                               # Implementation
zipped_result = zip(names, scores)                  # Convert iterator to list to view results   
print(list(zipped_result))                          # Output: [('Alice', 85), ('Bob', 92), ('Charlie', 78)]                   

