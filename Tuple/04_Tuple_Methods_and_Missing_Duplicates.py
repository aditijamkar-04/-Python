
# Tuple Methods


t = (34, 12, 5, 6, 7, 8, 90)

# index() method
print(t.index(34))
print(t.index(90))

t1 = (3, 4, 4, 4, 5, 6, 6, 6, 7, 7, 7, 8)

print(t1.index(4))

# Custom index function
def my_index(t, element):
    for i in range(len(t)):
        if t[i] == element:
            return i

    return -1


t = (3, 4, 4, 4, 5, 6, 6, 6, 7, 7, 7, 8)
element = 7

print(my_index(t, element))

# Tuple methods:
# 1. len()
# 2. min()
# 3. max()
# 4. sum()
# 5. sorted()
# 6. count()
# 7. index()
#
# We cannot delete a specific element of a tuple,
# but we can delete the entire tuple using del.
#
# We cannot use:
# 1. append()
# 2. extend()
# 3. insert()

tt = (2, 2, 2, 4, 5, 6, 7, 8, 9, 9, 9, 0)

# count() method
print(tt.count(9))

# Deleting the entire tuple
del tt

# Swapsort
# WAP to find the missing number and duplicates.
# Having a tuple of 1 to n numbers.
# n = 10 -> 1, 2, 3, 4, ..., 10
#
# t = (1, 2, 3, 3, 5)
# Missing = 4
# Duplicate = 3

def finding_missing_duplicate_elements(t):
    missing = None
    duplicate = None

    for i in range(1, len(t) + 1):
        if t.count(i) == 0:
            missing = i
        elif t.count(i) > 1:
            duplicate = i

    return missing, duplicate


t = (1, 2, 3, 3, 5)
print(finding_missing_duplicate_elements(t))
