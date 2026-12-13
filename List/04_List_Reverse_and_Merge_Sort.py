
# Converted from Jupyter Notebook; cell order is preserved.
# Source notebook: 13.Inbiuild data structure in python and in List.ipynb


# 1. Reversing a List Using Two Pointers

# Two-pointer approach:
# Use one pointer at the beginning and another at the end.
# Swap their elements and move both pointers towards the centre.
# The original list is modified.


def reverse_lst(lst):

    i = 0
    j = len(lst) - 1

    while i < j:

        lst[i], lst[j] = lst[j], lst[i]

        i += 1
        j -= 1

    return lst


# Test Case
lst = [10, 20, 30, 40, 50]

result = reverse_lst(lst)

print("Reversed list:", result)


# 2. Reversing a List Using a Function

# This approach also uses two pointers.
# The function modifies the original list and returns it.
# This is an alternative implementation of the same logic.


def reverse_list(lst):

    start = 0
    end = len(lst) - 1

    while start < end:

        temp = lst[start]
        lst[start] = lst[end]
        lst[end] = temp

        start += 1
        end -= 1

    return lst


# Test Case
lst = [1, 2, 3, 4, 5]

print("Reversed list:", reverse_list(lst))


# 3. Merge Sort Algorithm

# Merge Sort:
# Merge Sort is a Divide and Conquer sorting algorithm.
#
# Steps:
# 1. Divide the list into two halves.
# 2. Recursively divide each half.
# 3. Continue until each sublist contains one element.
# 4. Merge the smaller sorted lists.
# 5. Return the final sorted list.


# 3.1 Merging Two Sorted Lists

# merging() - Combines two sorted sublists into one sorted list.
# It compares elements from both lists and adds the smaller
# element to the result.


def merging(left_lst, right_lst):

    i = 0
    j = 0

    result = []

    while i < len(left_lst) and j < len(right_lst):

        if left_lst[i] <= right_lst[j]:

            result.append(left_lst[i])
            i += 1

        else:

            result.append(right_lst[j])
            j += 1

    # Add remaining elements from the left list.
    while i < len(left_lst):

        result.append(left_lst[i])
        i += 1

    # Add remaining elements from the right list.
    while j < len(right_lst):

        result.append(right_lst[j])
        j += 1

    return result


# 3.2 Merge Sort Using Recursion

# Base Case:
# If the list contains zero or one element,
# it is already sorted.
#
# Recursive Case:
# Divide the list into two halves.
# Sort both halves recursively.
# Merge the sorted halves.


def merge_sort(lst):

    if len(lst) <= 1:
        return lst

    mid = len(lst) // 2

    left_lst = lst[:mid]
    right_lst = lst[mid:]

    # Recursively sort the left half.
    left_sorted = merge_sort(left_lst)

    # Recursively sort the right half.
    right_sorted = merge_sort(right_lst)

    # Merge both sorted halves.
    return merging(left_sorted, right_sorted)


# Test Case
lst = [23, 11, 67, 33, -45, -100, 78, 89, 12, 99, 110]

result = merge_sort(lst)

print("Original list:", lst)
print("Sorted list:", result)
