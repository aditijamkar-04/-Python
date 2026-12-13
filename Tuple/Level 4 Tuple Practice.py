
# 1. Remove duplicates and sort the tuple.
t = (3, 3, 5, 6, 6, 4, 1, 2)
print(tuple(sorted(set(t))))


# 2. Check whether all elements are positive.
t = (4, 8, 2, 10, 7)
print(all(x > 0 for x in t))


# 3. Check whether at least one element is negative.
t = (5, 8, -2, 10, 7)
print(any(x < 0 for x in t))


# 4. Find the frequency of the most repeated element.
t = (2, 4, 2, 7, 4, 2, 9, 4, 4)
print(max(t.count(x) for x in set(t)))


# 5. Check whether a tuple contains duplicates.
t = (1, 2, 3, 4, 3)
print(len(t) != len(set(t)))


# 6. Check whether all elements are unique.
t = (10, 20, 30, 40)
print(len(t) == len(set(t)))


# 7. Find the index of the minimum value.
t = (25, 10, 40, 5, 30)
print(t.index(min(t)))
