
# Converted from Jupyter Notebook; cell order is preserved.
# Source notebook: 13.Inbiuild data structure in python and in List.ipynb


# 1. Finding Common Elements Between Two Lists

# Common elements are the elements that are present
# in both lists.
#
# Approach:
# 1. Traverse the first list.
# 2. Compare each element with every element in the second list.
# 3. If a match is found, add it to the result list.


def common_elements(lst1, lst2):

    result = []

    for i in lst1:

        for j in lst2:

            if i == j:
                result.append(i)

    return result


# Test Case
lst1 = [3, 4, 5, 6, 7, 8, 9]
lst2 = [7, 8, 9, 10, 15]

result = common_elements(lst1, lst2)

print("Common elements:", result)


# 2. Counting Common Elements Between Two Lists

# This function finds common elements and counts the
# number of matching pairs.
#
# If duplicate values occur in either list, each matching
# pair is counted separately.


def count_common_elements(lst1, lst2):

    result = []
    count = 0

    for i in lst1:

        for j in lst2:

            if i == j:

                result.append(i)
                count += 1

    return result, count


# Test Case
lst1 = [3, 4, 5, 6, 7, 8, 9]
lst2 = [7, 8, 9, 10, 15]

result, count = count_common_elements(lst1, lst2)

print("Common elements:", result)
print("Number of common elements:", count)


# 3. Finding the Difference Between Maximum and Minimum Elements

# Difference = Maximum element - Minimum element
#
# Approach:
# 1. Find the maximum element.
# 2. Find the minimum element.
# 3. Subtract minimum from maximum.


def diff_element(lst):

    if len(lst) == 0:
        raise ValueError("List cannot be empty")

    maximum = max(lst)
    minimum = min(lst)

    difference = maximum - minimum

    return difference


# Test Case
lst = [23, 11, 67, 33, -45, -100, 78, 89, 12, 99, 110]

result = diff_element(lst)

print("Difference between maximum and minimum:", result)
