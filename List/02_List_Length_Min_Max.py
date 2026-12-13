
# Converted from Jupyter Notebook; cell order is preserved.
# Source notebook: 13.Inbiuild data structure in python and in List.ipynb


# ============================================================
# 1. Finding Maximum and Minimum Using Built-in Functions
# ============================================================

# max() - Returns the largest element from a list.
# min() - Returns the smallest element from a list.

lst = [3, 4, 5, 100, 7, 8]

print("Maximum element:", max(lst))
print("Minimum element:", min(lst))


# ============================================================
# 2. Finding Minimum and Maximum Using a Function
# ============================================================

# Approach:
# 1. Initialize minimum and maximum with the first element.
# 2. Traverse the remaining elements.
# 3. Update minimum if a smaller element is found.
# 4. Update maximum if a larger element is found.
# 5. Return both values.

def min_max(lst):

    if len(lst) == 0:
        raise ValueError("List cannot be empty")

    min_ele = lst[0]
    max_ele = lst[0]

    for i in range(1, len(lst)):

        if lst[i] < min_ele:
            min_ele = lst[i]

        if lst[i] > max_ele:
            max_ele = lst[i]

    return min_ele, max_ele


# Test Case
lst = [3, 4, 5, 100, 7, 8]

minimum, maximum = min_max(lst)

print("Minimum element:", minimum)
print("Maximum element:", maximum)


# ============================================================
# 3. Finding Minimum and Maximum Using Divide and Conquer
# ============================================================

# Divide and Conquer:
# Divide the problem into smaller subproblems.
# Solve each subproblem recursively.
# Combine the results to get the final answer.


# ------------------------------------------------------------
# 3.1 Finding the Bigger Element
# ------------------------------------------------------------

# bigger() - Returns the greater value between two elements.

def bigger(a, b):

    if a > b:
        return a
    else:
        return b


# ------------------------------------------------------------
# 3.2 Finding the Smaller Element
# ------------------------------------------------------------

# smaller() - Returns the smaller value between two elements.

def smaller(a, b):

    if a < b:
        return a
    else:
        return b


# ------------------------------------------------------------
# 3.3 Divide and Conquer Implementation
# ------------------------------------------------------------

# Base Case 1:
# If the sublist contains only one element,
# that element is both minimum and maximum.
#
# Base Case 2:
# If the sublist contains two elements,
# compare them and return minimum and maximum.
#
# Recursive Case:
# Divide the list into two halves.
# Find minimum and maximum in both halves.
# Combine their results.


def min_max_DnC(lst, low, high):

    # Base Case 1: Only one element.
    if low == high:

        min_ele = lst[low]
        max_ele = lst[low]

        return min_ele, max_ele

    # Base Case 2: Only two elements.
    elif high == low + 1:

        if lst[low] < lst[high]:

            min_ele = lst[low]
            max_ele = lst[high]

        else:

            min_ele = lst[high]
            max_ele = lst[low]

        return min_ele, max_ele

    # Recursive Case: Divide the list into two halves.
    else:

        mid = (low + high) // 2

        # Find minimum and maximum in the left half.
        left_min, left_max = min_max_DnC(lst, low, mid)

        # Find minimum and maximum in the right half.
        right_min, right_max = min_max_DnC(lst, mid + 1, high)

        # Combine the results of both halves.
        original_min = smaller(left_min, right_min)
        original_max = bigger(left_max, right_max)

        return original_min, original_max


# ------------------------------------------------------------
# 3.4 Wrapper Function
# ------------------------------------------------------------

# This function validates the list and calls the recursive
# Divide and Conquer function with the correct indices.

def find_min_max_DnC(lst):

    if len(lst) == 0:
        raise ValueError("List cannot be empty")

    low = 0
    high = len(lst) - 1

    return min_max_DnC(lst, low, high)


# Test Case
lst = [23, 11, 67, 33, -45, -100, 78, 89, 12, 99, 110]

minimum, maximum = find_min_max_DnC(lst)

print("Minimum element:", minimum)
print("Maximum element:", maximum)
