
# Converted from Jupyter Notebook; cell order is preserved.
# Source notebook: 13.Inbiuild data structure in python and in List.ipynb


# 1. Removing an Element Using remove()

# remove(element) - Removes the first occurrence of the
# specified element from the list.
# It modifies the original list.
# If the element is not found, Python raises ValueError.

lst = [10, 20, 30, 20, 40, 50]

lst.remove(20)

print("Updated list:", lst)


# 2. Creating a Custom Remove Function

# my_remove() - Creates a new list by excluding all occurrences
# of the specified element.
# Unlike the built-in remove(), this function removes all
# matching occurrences.


def my_remove(lst, element):

    new_lst = []

    for i in lst:

        if i != element:
            new_lst.append(i)

    return new_lst


# Test Case
lst = [10, 20, 30, 20, 40, 50]

result = my_remove(lst, 20)

print("Original list:", lst)
print("New list:", result)


# 3. Removing an Element Using pop()

# pop(index) - Removes and returns the element at the
# specified index.
# If no index is provided, it removes the last element.
# It modifies the original list.

lst = [10, 20, 30, 40, 50]

removed_element = lst.pop(2)

print("Removed element:", removed_element)
print("Updated list:", lst)


# 4. Creating a Custom Pop Function

# my_pop() - Removes the element at the specified index.
# It returns the removed element and a new list.
# The original list remains unchanged.


def my_pop(lst, index):

    n = len(lst)

    if index < 0:
        index = n + index

    if index < 0 or index >= n:
        raise IndexError("List index out of range")

    removed_element = lst[index]

    new_lst = []

    for i in range(n):

        if i != index:
            new_lst.append(lst[i])

    return removed_element, new_lst


# Test Case
lst = [10, 20, 30, 20, 40, 50]

removed_element, result = my_pop(lst, 2)

print("Removed element:", removed_element)
print("Original list:", lst)
print("New list:", result)


# 5. Counting Elements Using count()

# count(element) - Returns the number of occurrences
# of the specified element in the list.

lst = [10, 20, 30, 20, 40, 20, 50]

print("Count of 20:", lst.count(20))


# 6. Creating a Custom Count Function

# my_count() - Counts how many times the specified
# element occurs in the list.


def my_count(lst, element):

    count = 0

    for i in lst:

        if i == element:
            count += 1

    return count


# Test Case
lst = [10, 20, 30, 20, 40, 20, 50]

print("Count of 20:", my_count(lst, 20))


# 7. Finding an Element's Index Using index()

# index(element) - Returns the index of the first occurrence
# of the specified element.
# If the element is not found, Python raises ValueError.

lst = [10, 20, 30, 40, 20, 50]

print("Index of 20:", lst.index(20))


# 8. Creating a Custom Index Function

# my_index() - Returns the index of the first occurrence
# of the specified element.
# Raises ValueError if the element is not found.


def my_index(lst, element):

    for i in range(len(lst)):

        if lst[i] == element:
            return i

    raise ValueError(
        f"{element} is not in list"
    )


# Test Case
lst = [10, 20, 30, 40, 20, 50]

print("Index of 20:", my_index(lst, 20))


# 9. Clearing a List Using clear()

# clear() - Removes all elements from the list.
# It modifies the original list and makes it empty.

lst = [10, 20, 30, 40, 50]

lst.clear()

print("Cleared list:", lst)


# 10. Creating a Custom Clear Function

# my_clear() - Returns an empty list.
# It does not modify the original list.


def my_clear(lst):

    return []


# Test Case
lst = [10, 20, 30, 40, 50]

result = my_clear(lst)

print("Original list:", lst)
print("New empty list:", result)


# 11. Copying a List Using copy()

# copy() - Creates a shallow copy of the original list.
# Changes to the outer list do not affect the other outer list.
# Nested mutable objects are still shared.

lst1 = [10, 20, 30, 40, 50]

lst2 = lst1.copy()

print("Original list:", lst1)
print("Copied list:", lst2)


# 12. Creating a Custom Copy Function

# copying() - Creates a new list by traversing the original
# list and appending each element to the new list.


def copying(lst):

    empty_lst = []

    for i in lst:
        empty_lst.append(i)

    return empty_lst


# Test Case
lst1 = [10, 20, 30, 40, 50]

lst2 = copying(lst1)

print("Original list:", lst1)
print("Copied list:", lst2)
