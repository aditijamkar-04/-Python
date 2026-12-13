
# Tuple


# It is also a linear data structure.
# Heterogeneous collection of data items.
#
# Syntax:
# tuple_name = (items1, items2, ..., itemsn)
#
# Tuple index starts from 0.
# Accessing tuple elements:
# 1. Single element - indexing
# 2. Multiple elements - slicing
#
# Tuple is immutable: We cannot change the content of a tuple.

# Creating an empty tuple
t1 = ()
print(type(t1))

# Creating a tuple with different data types
t1 = (23, 67.8, "abc", True)
print(t1)

# Accessing tuple elements
t2 = (45, 67, 89, 90, 99, 12)

print(t2[5])

# Slicing a tuple
print(t2[3:5])
print(t2[2:6])

# Tuples are immutable
# t1[3] = 100

# Converting tuple into a list
lst1 = list(t1)
print(lst1)

# Modifying list elements
lst1[3] = 100
print(lst1)

# Converting list back into tuple
t2 = tuple(lst1)
print(t2)

# Tuple addition
t1 = (2, 3, 4, 5)
t2 = (6, 7, 8, 9)

print(t1 + t2)

# Tuple subtraction is not supported
# print(t1 - t2)

# Tuple multiplication
print(t1 * 5)

# Operations on tuple
print(len(t2))
print(sum(t2))
print(max(t2))
print(min(t2))

# Sorting a tuple
t = (34, 11, -22, 56, 99, 2, 3, 4, 17)

print(sorted(t))
print(tuple(sorted(t)))
