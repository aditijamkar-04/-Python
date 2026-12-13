
# Converted from Jupyter Notebook; cell order is preserved.
# Source notebook: 13.Inbiuild data structure in python and in List.ipynb


# ============================================================
# 1. Adding Elements to a List Using append()
# ============================================================

# append() - Adds a single element at the end of the list.
# It modifies the original list.

lst = [10, 20, 30, 40]

lst.append(50)

print("Updated list:", lst)


# ============================================================
# 2. Creating a Custom Append Function
# ============================================================

# my_append() - Adds an element to the list using the + operator.
# It returns a new list instead of modifying the original list.

def my_append(lst, element):

    return lst + [element]


# Test Case
lst = [10, 20, 30, 40]

result = my_append(lst, 50)

print("Original list:", lst)
print("New list:", result)


# ============================================================
# 3. Copying One List into Another List
# ============================================================

# A list can be copied by traversing the original list
# and adding each element to a new list.


# ------------------------------------------------------------
# 3.1 Incorrect Approach: Assigning Values to Empty List
# ------------------------------------------------------------

# The following approach produces an IndexError.
# Reason: lst2 is empty, so lst2[i] does not exist yet.

# lst1 = [10, 20, 30, 40, 50]
# lst2 = []
#
# for i in range(len(lst1)):
#     lst2[i] = lst1[i]


# ------------------------------------------------------------
# 3.2 Copying Using a Preallocated List
# ------------------------------------------------------------

# Create a new list with the required number of positions.
# Then assign each element using its index.

lst1 = [10, 20, 30, 40, 50]

lst2 = [0] * len(lst1)

for i in range(len(lst1)):
    lst2[i] = lst1[i]

print("Original list:", lst1)
print("Copied list:", lst2)


# ============================================================
# 4. Appending Without Using the + Operator
# ============================================================

# append_without_plus() - Creates a new list with one extra
# position, copies the existing elements and adds the new element.

def append_without_plus(lst, element):

    new_lst = [0] * (len(lst) + 1)

    for i in range(len(lst)):
        new_lst[i] = lst[i]

    new_lst[len(lst)] = element

    return new_lst


# Test Case
lst = [10, 20, 30, 40]

result = append_without_plus(lst, 50)

print("Original list:", lst)
print("New list:", result)


# ============================================================
# 5. Appending an Element Using Recursion
# ============================================================

# append_recursive() - Adds an element at the end of a list
# using recursion.
#
# Base Case:
# If the list is empty, return a list containing the element.
#
# Recursive Case:
# Keep the first element and recursively process the remaining
# elements.


def append_recursive(lst, element):

    if len(lst) == 0:
        return [element]

    return [lst[0]] + append_recursive(lst[1:], element)


# Test Case
lst = [10, 20, 30, 40]

result = append_recursive(lst, 50)

print("Original list:", lst)
print("New list:", result)


# ============================================================
# 6. Difference Between append() and extend()
# ============================================================

# append() - Adds the entire object as a single element.
# extend() - Adds each element of an iterable separately.


# ------------------------------------------------------------
# 6.1 Using append()
# ------------------------------------------------------------

lst7 = [10, 20, 30]
lst8 = [40, 50, 60]

lst7.append(lst8)

print("Using append():", lst7)


# ------------------------------------------------------------
# 6.2 Using extend()
# ------------------------------------------------------------

lst7 = [10, 20, 30]
lst8 = [40, 50, 60]

lst7.extend(lst8)

print("Using extend():", lst7)


# ============================================================
# 7. Merging Two Sorted Lists
# ============================================================

# merging_two_lst() - Merges two already sorted lists into
# one sorted list.
#
# Approach:
# 1. Compare the current elements of both lists.
# 2. Add the smaller element to the result.
# 3. Move the corresponding index forward.
# 4. Add any remaining elements.


def merging_two_lst(lst1, lst2):

    i = 0
    j = 0

    result = []

    while i < len(lst1) and j < len(lst2):

        if lst1[i] <= lst2[j]:
            result.append(lst1[i])
            i += 1

        else:
            result.append(lst2[j])
            j += 1

    # Add remaining elements from the first list.
    while i < len(lst1):
        result.append(lst1[i])
        i += 1

    # Add remaining elements from the second list.
    while j < len(lst2):
        result.append(lst2[j])
        j += 1

    return result


# Test Case
lst1 = [10, 30, 50, 70]
lst2 = [20, 40, 60, 80]

result = merging_two_lst(lst1, lst2)

print("Merged sorted list:", result)


# ============================================================
# 8. Inserting an Element Using insert()
# ============================================================

# insert(index, element) - Inserts an element at the specified
# position in the list.
# Existing elements are shifted to the right.

lst = [10, 20, 30, 40, 50]

lst.insert(2, 100)

print("Updated list:", lst)


# ============================================================
# 9. Creating a Custom Insert Function
# ============================================================

# my_insert() - Inserts an element at a specified index
# without using the built-in insert() method.
#
# It returns a new list and does not modify the original list.
#
# This implementation supports valid Python-style insertion
# positions, including negative indices.


def my_insert(lst, index, element):

    n = len(lst)

    # Convert a negative index into a positive index.
    if index < 0:
        index = max(0, n + index)

    # If index is greater than the list length,
    # insert the element at the end.
    if index > n:
        index = n

    new_lst = [0] * (n + 1)

    # Copy elements before the insertion position.
    for i in range(index):
        new_lst[i] = lst[i]

    # Insert the new element.
    new_lst[index] = element

    # Copy the remaining elements one position to the right.
    for i in range(index, n):
        new_lst[i + 1] = lst[i]

    return new_lst


# Test Case
lst = [10, 20, 30, 40, 50]

result = my_insert(lst, 3, 1000)

print("Original list:", lst)
print("New list:", result)
