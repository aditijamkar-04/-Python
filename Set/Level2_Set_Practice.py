
# 1. Create an Empty Set

s = set()
print(type(s))
print(s)


# 2. Create a Set of Numbers

s = {1, 2, 3, 4}
print(s)


# 3. Check Whether an Element Exists in a Set

s = {10, 20, 30}

print(20 in s)
print(40 in s)


# Check Whether an Element Does Not Exist.

print(20 not in s)
print(40 not in s)


# 4. Remove Duplicate Values from a List Using a Set

l = [1, 2, 3, 4, 4, 5, 6, 6, 1]
print(set(l))


# 5. Convert a Set into a List

s = {1, 2, 3, 4, 5}
print(list(s))


# Convert a Set into a Tuple

print(tuple(s))


# 6. Find the Length of a Set

# What is the output? Remember that sets are unordered.

s = {1, 2, 2, 3, 3, 3}
print(len(s))


# 7. Find the Difference in Both Directions

a = {1, 2, 3}
b = {3, 4, 5}

print(a - b)
print(b - a)


# 8. Find Elements That Are in a or b but Not in c

a = {1, 2, 3}
b = {3, 4, 5}
c = {3, 5}

d = a.union(b)
print(d.difference(c))


# 9. Can a Set Contain a List?

# No. Lists are unhashable, so this raises TypeError.

# s = {1, 2, [3, 4]}
# print(s)


# 10. Can a Set Contain a Tuple?

s = {1, 2, (3, 4)}
print(s)

# Yes. A tuple can be a set element if all its contents are hashable.


# 11. Create an Immutable Set Using frozenset()

s = frozenset([1, 2, 3])
print(2 in s)

# frozenset cannot be modified.
# s.add(4)  # AttributeError


# 12. Add an Element to a Normal Set

s = set([1, 2, 3])
print(2 in s)

a = s.add(4)
print(a)       # add() modifies the set and returns None.
print(s)


# 13. Find Unique Characters in a String Using set()

s = "banana"
print(set(s))
