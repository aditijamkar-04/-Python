
# Membership Operators

# Definition:
# Membership operators are used to check whether an element
# exists in a sequence or collection.
# They return either True or False.

# Operators:
# in      - Returns True if the element is present.
# not in  - Returns True if the element is not present.


# 1. Membership Operators with Lists

fruits = ["apple", "banana", "mango"]

print("apple" in fruits)
print("grape" not in fruits)


# 2. Checking Element Presence

c1 = [2, 3, 4, 5, 6, 7, 8]

print(5 in c1)
print(10 in c1)
print(5 not in c1)


# 3. Membership with Nested Lists

c3 = [1, 2, 3, 4, 5, 6]

# Checks whether [3, 4] exists as a single element.
# It does not check whether 3 and 4 exist separately.

print([3, 4] in c3)


# 4. Membership with Nested List Elements

c4 = [1, 2, 3, 4, 5, 6, [3, 4]]

# Here, [3, 4] is a nested list and exists as one element.

print([3, 4] in c4)
