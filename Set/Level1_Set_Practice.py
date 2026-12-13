
# 1. Set Built-in Functions

t = {10, 20, 30, 20, 40}

print(len(t))                     # len() — Count elements
print(max(t))                     # max() — Find largest value
print(min(t))                     # min() — Find smallest value
print(sum(t))                     # sum() — Add all values
print(sorted(t))                  # sorted() — Sort the set
print(set(sorted(t)))             # Convert sorted list back to set
print(any(t))                     # any() — At least one value is True
print(all(t))                     # all() — All values are True

# print(t.count(20))              # Sets don't have count().
# print(20 in s)                  # Check membership using in.
# print(t.index(30))              # Sets don't support indexing.
# Instead of index() and count(), use membership and other set operations.


# 2. sorted()

s = {40, 10, 30, 20}
print(sorted(s))


# 3. any() — At least one value is True

s = {0, 0, 10}
print(any(s))                     # Because 10 is considered True.


# 4. all() — All values are True

s = {10, 20, 30}
print(all(s))

s = {10, 20, 0}
print(all(s))


# 5. set() — Convert a List into a Set

numbers = [10, 20, 10, 30, 20]
s = set(numbers)                  # Remove duplicates from a list.
print(s)


# 6. enumerate() — Index + Value

s = {10, 20, 30}

for index, value in enumerate(s):
    print(index, value)

# You can use enumerate() with a set, but sets don't have fixed indexes or order.


# 7. zip() — Combine Sets

names = {"Amit", "Rahul", "Sneha"}
marks = {80, 90, 85}

for name, mark in zip(names, marks):
    print(name, mark)


# 8. zip() — Combine Tuples

names = ("Amit", "Rahul", "Sneha")
marks = (80, 90, 85)

for name, mark in zip(names, marks):
    print(name, mark)

# For zip(), lists or tuples are usually better.


# 9. add() — Add One Element

s = {10, 20, 30}
s.add(40)
print(s)


# 10. remove() — Remove an Element

s = {10, 20, 30, 40}
s.remove(30)
print(s)

# remove() raises KeyError if the element doesn't exist.

# s = {10, 20, 30}
# s.remove(50)


# 11. discard() — Remove Safely

s = {10, 20, 30, 40}
s.discard(50)                     # Does nothing if the element doesn't exist.
print(s)


# 12. pop() — Remove an Element

s = {10, 20, 30}
x = s.pop()
print(x)                          # Cannot predict which element pop() removes.
print(s)


# 13. clear() — Remove Everything

s = {10, 20, 30}
s.clear()
print(s)


# 14. Set Operations

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}


# Union — Combines all elements.

print(a | b)
print(a.union(b))


# Intersection — Finds common elements.

print(a & b)
print(a.intersection(b))


# Difference — Elements in a but not in b.

print(a - b)
print(a.difference(b))


# Symmetric Difference — Elements in either set but not both.

print(a ^ b)
print(a.symmetric_difference(b))


# isdisjoint() — Check whether two sets have no common elements.

print(a.isdisjoint(b))


# 15. issubset() — Check Whether One Set Is a Subset

s2 = {1, 2, 3, 4, 5, 6}
s3 = {5, 6}

print(s3.issubset(s2))


# 16. issuperset() — Check Whether One Set Is a Superset

print(s2.issuperset(s3))


# 17. Add an Element to a Set

s = {1, 2, 3, 4}
s.add(5)
print(s)


# 18. Add a Duplicate Element to a Set

s = {1, 2, 3, 4}
s.add(2)
print(s)                          # Set remains unchanged.


# 19. update() — Add Multiple Elements

a = {1, 2}
b = {2, 3}

a.update(b)
print(a)


# 20. intersection_update() — Keep Only Common Elements

a = {1, 2}
b = {2, 3}

a.intersection_update(b)
print(a)


# 21. difference_update() — Remove Common Elements from a

a = {1, 2}
b = {2, 3}

a.difference_update(b)
print(a)


# 22. symmetric_difference_update() — Keep Elements in Exactly One Set

a = {1, 2}
b = {2, 3}

a.symmetric_difference_update(b)
print(a)


# 23. Check Whether Two Sets Are Equal

a = {1, 2, 3}
b = {3, 2, 1}

print(a == b)


# 24. Find Common Elements Across Three Sets

a = {1, 2, 3, 4}
b = {2, 3, 4}
c = {0, 2, 4}

print(a.intersection(b, c))


# 25. Check Whether an Empty Set Is a Subset of Another Set

a = set()
b = {1, 2, 3}

print(a.issubset(b))
