
# Converted from Jupyter Notebook; cell order is preserved.


# 1. Difference Between remove() and pop()

# remove() - Removes the first occurrence of an element using its value.
# pop() - Removes an element using its index and returns the removed element.

numbers = [10, 20, 30, 20, 40]

numbers.remove(20)
print("After remove():", numbers)

removed_element = numbers.pop(1)

print("Removed element:", removed_element)
print("After pop():", numbers)


# 2. Built-in Functions for Lists

# len() - Returns the number of elements in a list.
# max() - Returns the largest element.
# min() - Returns the smallest element.
# sum() - Returns the sum of all numeric elements.
# sorted() - Returns a new sorted list without modifying the original list.

numbers = [10, 200, 30, 40]

print("Length:", len(numbers))
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Sum:", sum(numbers))
print("Sorted list:", sorted(numbers))
print("Original list:", numbers)


# 3. Converting a String into a List Using list()

# list() - Converts an iterable into a list.
# Each character of a string becomes an individual list element.

s = "Python"

print(list(s))


# 4. Creating a List Using Square Brackets

# [s] - Creates a list containing the entire string as one element.
# It does not split the string into individual characters.

s = "Python"

print([s])


# 5. Converting a Tuple into a List

# list() can also convert a tuple into a list.

x = list((10, 20, 30))

print(x)


# 6. Using any() Function

# any() - Returns True if at least one element in an iterable is True.
# Returns False if all elements are False.

numbers = [1, 0, 0, 0]

print(any(numbers))


# 7. Checking Whether Any Number Is Odd

# any() with a generator expression checks whether
# at least one number satisfies the given condition.

numbers = [2, 4, 7, 8]

print(any(i % 2 != 0 for i in numbers))


# 8. Using all() Function

# all() - Returns True if every element in an iterable is True.
# Returns False if at least one element is False.

numbers = [2, 4, 6, 8]

print(all(i % 2 == 0 for i in numbers))


# 9. Checking Whether All Numbers Are Even

# all() checks whether every number satisfies the condition.

numbers = [2, 4, 7, 8]

print(all(i % 2 == 0 for i in numbers))


# 10. Using enumerate() Function

# enumerate() - Returns both the index and value
# while traversing an iterable.
#
# It avoids manually maintaining an index variable.

fruits = ["Apple", "Banana", "Mango"]

for index, fruit in enumerate(fruits):

    print(index, fruit)


# 11. Traversing a List Without enumerate()

# range(len()) - Generates the indices of a list.
# Elements are accessed using their indices.

fruits = ["Apple", "Banana", "Mango"]

for i in range(len(fruits)):

    print(i, fruits[i])


# 12. Using zip() Function

# zip() - Combines corresponding elements from two or more iterables.
# It stops when the shortest iterable is exhausted.

names = ["Aditi", "Rahul", "Priya"]
marks = [85, 90, 78]

for name, mark in zip(names, marks):

    print(name, mark)


# 13. Converting zip() Output into a List

# zip() returns an iterator.
# list() converts its output into a list of tuples.

a = [1, 2, 3]
b = [4, 5, 6]

print(list(zip(a, b)))


# 14. Adding an Element Using append()

# append() - Adds one element at the end of the list.
# It modifies the original list.

numbers = [1, 2, 3]

numbers.append(4)

print(numbers)


# 15. Adding Multiple Elements Using extend()

# extend() - Adds elements of an iterable individually
# at the end of the list.
# It modifies the original list.

numbers = [1, 2, 3]

numbers.extend([4, 5, 6])

print(numbers)


# 16. Difference Between append() and extend()

# append() - Adds the complete object as a single element.
# extend() - Adds each element of the iterable individually.

numbers = [1, 2, 3]

numbers.append([4, 5])

print("Using append():", numbers)


numbers = [1, 2, 3]

numbers.extend([4, 5])

print("Using extend():", numbers)


# 17. Inserting an Element Using insert()

# insert(index, value) - Inserts an element at a specified position.
# Existing elements are shifted to the right.

numbers = [1, 2, 4]

numbers.insert(2, 3)

print(numbers)


# 18. Removing an Element Using remove()

# remove(value) - Removes the first occurrence of the specified value.

numbers = [10, 20, 30, 20]

numbers.remove(20)

print(numbers)


# 19. Removing the Last Element Using pop()

# pop() without an index removes and returns the last element.

numbers = [10, 20, 30]

removed_element = numbers.pop()

print("Removed element:", removed_element)
print("Updated list:", numbers)


# 20. Removing an Element Using Its Index

# pop(index) - Removes and returns the element at the given index.

numbers = [10, 20, 30]

removed_element = numbers.pop(1)

print("Removed element:", removed_element)
print("Updated list:", numbers)


# 21. Removing All Elements Using clear()

# clear() - Removes all elements from the list.
# The original list becomes empty.

numbers = [1, 2, 3, 4]

numbers.clear()

print(numbers)


# 22. Finding the Index of an Element Using index()

# index(value) - Returns the index of the first occurrence.
# Raises ValueError if the element is not found.

numbers = [10, 20, 30, 20]

print(numbers.index(20))


# 23. Updating an Element Using List Indexing

# List elements can be modified by assigning a new value
# to a valid index.

numbers = [10, 20, 30, 40]

numbers[2] = 100

print(numbers)


# 24. Counting Occurrences Using count()

# count(value) - Returns the number of times
# a specified element occurs in a list.

numbers = [10, 20, 20, 30, 20]

print(numbers.count(20))


# 25. Sorting a List Using sorted()

# sorted() - Returns a new sorted list.
# The original list remains unchanged.

numbers = [5, 2, 8, 1, 3]

result = sorted(numbers)

print("Sorted list:", result)
print("Original list:", numbers)


# 26. Sorting a List Using sort()

# sort() - Sorts the original list in ascending order.
# It modifies the original list and returns None.

numbers = [5, 2, 8, 1, 3]

numbers.sort()

print(numbers)


# 27. Sorting a List in Descending Order

# sort(reverse=True) - Sorts the original list
# in descending order.

numbers = [5, 2, 8, 1, 3]

numbers.sort(reverse=True)

print(numbers)


# 28. Copying a List Using copy()

# copy() - Creates a shallow copy of the original list.
# The new list is a separate outer list.

numbers = [1, 2, 3]

new_numbers = numbers.copy()

print("Original list:", numbers)
print("Copied list:", new_numbers)


# 29. Checking Whether an Element Exists Using in

# in - Membership operator.
# Returns True if the element exists in the list.
# Otherwise, returns False.

numbers = [10, 20, 30, 40]

print(30 in numbers)


# 30. Finding the Average of List Elements

# Average = Sum of elements / Number of elements.
# sum() calculates the total.
# len() calculates the number of elements.

numbers = [10, 20, 30, 40]

average = sum(numbers) / len(numbers)

print("Average:", average)


# 31. Checking Whether All Elements Are Positive

# all() returns True only if every element satisfies
# the condition x > 0.

numbers = [10, 20, 30, 40]

print(all(x > 0 for x in numbers))


# 32. Checking Whether Any Number Is Negative

# any() returns True if at least one element
# satisfies the condition x < 0.

numbers = [10, 20, -5, 40]

print(any(x < 0 for x in numbers))
