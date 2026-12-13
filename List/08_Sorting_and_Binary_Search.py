
# Converted from Jupyter Notebook; cell order is preserved.
# Source notebook: 13.Inbiuild data structure in python and in List.ipynb


# 1. Bubble Sort Using Nested Loops

# Bubble Sort:
# Bubble Sort is a comparison-based sorting algorithm.
#
# Approach:
# 1. Compare adjacent elements.
# 2. If the first element is greater than the second,
#    swap their positions.
# 3. Repeat the process until the list is sorted.
#
# This implementation sorts the list in ascending order.
# It modifies the original list.


def bubble_sort(lst):

    n = len(lst)

    for i in range(n - 1):

        for j in range(n - i - 1):

            if lst[j] > lst[j + 1]:

                lst[j], lst[j + 1] = lst[j + 1], lst[j]

    return lst


# Test Case
lst = [64, 34, 25, 12, 22, 11, 90]

result = bubble_sort(lst)

print("Sorted list:", result)


# 2. Bubble Sort Using a Single While Loop

# Approach:
# 1. Start comparing adjacent elements.
# 2. Swap them if they are in the wrong order.
# 3. If a swap happens, restart checking from the beginning.
# 4. If no swap happens during a complete pass,
#    the list is sorted.
#
# This is an alternative Bubble Sort implementation.


def bubble_sort_while(lst):

    i = 0
    n = len(lst)

    while i < n - 1:

        if lst[i] > lst[i + 1]:

            lst[i], lst[i + 1] = lst[i + 1], lst[i]

            # Restart comparisons after a swap.
            i = 0

        else:

            i += 1

    return lst


# Test Case
lst = [64, 34, 25, 12, 22, 11, 90]

result = bubble_sort_while(lst)

print("Sorted list:", result)


# 3. Binary Search Using Iteration

# Binary Search:
# Binary Search is an efficient searching algorithm
# that works only on a sorted list.
#
# Approach:
# 1. Find the middle element.
# 2. Compare it with the target element.
# 3. If both are equal, return True.
# 4. If the target is smaller, search the left half.
# 5. If the target is greater, search the right half.
# 6. Repeat until the element is found or the search range
#    becomes empty.
#
# Returns True if the element is found, otherwise False.


def binary_search_iterative(lst, key):

    low = 0
    high = len(lst) - 1

    while low <= high:

        mid = (low + high) // 2

        if lst[mid] == key:
            return True

        elif key < lst[mid]:
            high = mid - 1

        else:
            low = mid + 1

    return False


# Test Case
lst = [10, 20, 30, 40, 50, 60, 70, 80]

print("Element found:", binary_search_iterative(lst, 40))
print("Element found:", binary_search_iterative(lst, 90))


# 4. Binary Search Using Recursion

# Recursive Binary Search:
# This approach uses a function that calls itself
# to search in the left or right half.
#
# Base Case:
# If low becomes greater than high, the element is absent.
#
# Recursive Case:
# Compare the middle element with the target.
# Search the appropriate half recursively.
#
# Returns True if the element is found, otherwise False.


def binary_search_recursive(lst, low, high, key):

    # Base Case: Search range is empty.
    if low > high:
        return False

    mid = (low + high) // 2

    # Element found.
    if lst[mid] == key:
        return True

    # Search the left half.
    elif key < lst[mid]:

        return binary_search_recursive(
            lst, low, mid - 1, key
        )

    # Search the right half.
    else:

        return binary_search_recursive(
            lst, mid + 1, high, key
        )


# Wrapper Function
# Initializes the starting and ending indices.


def binary_search(lst, key):

    low = 0
    high = len(lst) - 1

    return binary_search_recursive(lst, low, high, key)


# Test Case
lst = [10, 20, 30, 40, 50, 60, 70, 80]

print("Element found:", binary_search(lst, 40))
print("Element found:", binary_search(lst, 90))
