
# Python Built-in Data Structures
# Topic 1 - List Basics and Traversal


# 1. Introduction to Lists

# A list is a linear data structure.
# It stores multiple elements in a single variable.
# A list can contain heterogeneous data types.
# Lists are mutable, which means we can modify their elements.
# Lists are ordered and allow duplicate elements.

# Syntax:
# list_name = [item1, item2, item3]


# 2. Create an Empty List

lst = []

print("Empty List:", lst)
print("Data Type:", type(lst))


# 3. Create a List with Elements

lst = [3, 4, 5, 6, 7, 8]

print("Original List:", lst)


# 4. Access List Elements Using Indexing

print("First Element:", lst[0])
print("Fourth Element:", lst[3])
print("Last Element:", lst[-1])


# 5. Modify List Elements

lst = [3, 4, 5, 6, 7, 8]

lst[3] = 100

print("Modified List:", lst)


# 6. Find Number of Elements Using len()

lst = [3, 4, 5, 100, 7, 8]

print("Length of List:", len(lst))


# 7. Traverse a List Using For Loop

lst = [3, 4, 5, 100, 7, 8]

for element in lst:
    print(element)


# 8. Traverse a List Using Indexing

lst = [3, 4, 5, 100, 7, 8]

for i in range(len(lst)):
    print(lst[i])


# 9. Print List Indices Using For Loop

lst = [3, 4, 5, 100, 7, 8]

for i in range(len(lst)):
    print(i)


# 10. Find Length of a List Without Using len()

def my_length(lst):
    count = 0

    for element in lst:
        count += 1

    return count


lst = [3, 4, 5, 100, 7, 8]

result = my_length(lst)
print("Length of List:", result)


# 11. Find Length of a List Using Recursion

def my_length_recursion(lst):
    if lst == []:
        return 0
    else:
        return 1 + my_length_recursion(lst[1:])


lst = [3, 4, 5, 100, 7, 8]

result = my_length_recursion(lst)
print("Length Using Recursion:", result)
