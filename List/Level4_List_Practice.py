
# Converted from Jupyter Notebook; cell order is preserved.
# Source notebook: 13.Level4_list_practice.ipynb


# ============================================================
# 1. Create a Function to Find the Largest Element
# ============================================================

def largest_ele(lst):
    if len(lst) == 0:
        return "List is Empty"

    largest = lst[0]

    for digit in lst:
        if digit > largest:
            largest = digit

    return largest                 # Alternative: return max(lst)


print(largest_ele([1, 32, 3, 43, 4, 40, 9]))


# ============================================================
# 2. Create a Function to Find the Second-Largest Element
# ============================================================

def second_largest(lst):
    if len(lst) < 2:
        return "Not Enough Elements"

    largest = None
    second = None

    for digit in lst:
        if largest is None or digit > largest:
            if digit != largest:
                second = largest
            largest = digit

        elif digit != largest and (second is None or digit > second):
            second = digit

    if second is None:
        return "Second-Largest Element Not Found"

    return second

    # Alternative approach:
    # unique = list(set(lst))
    # unique.sort()
    # return unique[-2]


print(second_largest([1, 32, 3, 43, 4, 40, 9]))


# ============================================================
# 3. Find All Duplicate Elements
# ============================================================

def duplicate_ele(lst):
    seen = []
    duplicate = []

    for i in lst:
        if i in seen:
            if i not in duplicate:
                duplicate.append(i)
        else:
            seen.append(i)

    return duplicate

    # Alternative approach:
    # for x in set(lst):
    #     if lst.count(x) > 1:
    #         duplicate.append(x)


print(duplicate_ele([1, 32, 3, 43, 4, 40, 9, 3, 4]))


# ============================================================
# 4. Remove Duplicates Without Changing Order
# ============================================================

def remove_duplicates(lst):
    seen = []

    for i in lst:
        if i not in seen:
            seen.append(i)

    return seen

    # Alternative approach:
    # return list(dict.fromkeys(lst))


print(remove_duplicates([1, 32, 3, 43, 4, 40, 9, 3, 4]))


# ============================================================
# 5. Find the Most Frequent Element
# ============================================================

def freq_ele(lst):
    if len(lst) == 0:
        return "List is Empty"

    freq = lst[0]

    for i in lst:
        if lst.count(i) > lst.count(freq):
            freq = i

    return freq

    # Alternative approach:
    # return max(set(lst), key=lst.count)


print(freq_ele([1, 32, 3, 43, 4, 4, 9, 3, 4]))


# ============================================================
# 6. Find the Least Frequent Element
# ============================================================

def least_freq_ele(lst):
    if len(lst) == 0:
        return "List is Empty"

    freq = lst[0]

    for i in lst:
        if lst.count(i) < lst.count(freq):
            freq = i

    return freq

    # Alternative approach:
    # return min(set(lst), key=lst.count)


print(least_freq_ele([1, 32, 3, 43, 4, 4, 9, 3, 4]))
