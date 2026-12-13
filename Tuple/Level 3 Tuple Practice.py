
# 1. Find the third-largest distinct number.
t = (10, 50, 20, 80, 50, 30, 80)
s = tuple(sorted(set(t)))

if len(s) >= 3:
    print(s[-3])
else:
    print("Third-largest distinct value does not exist.")


# 2. Find the median of a tuple (odd number of elements).
t = (10, 20, 30, 40, 50)
print(t[len(t) // 2])


# 3. Find the median of a tuple (even number of elements).
t = tuple(sorted((10, 20, 30, 40)))
print((t[1] + t[2]) / 2)


# 4. Reverse each of two tuples and concatenate them.
a = (1, 2, 3)
b = (4, 5, 6)

c = a[::-1]
d = b[::-1]

print(c + d)


# 5. Find the elements common to three tuples.
a, b, c = (1, 2, 3, 4), (2, 3, 5), (0, 2, 3)
print(tuple(sorted(set(a) & set(b) & set(c))))


# 6. Check whether two tuples contain the same elements,
# regardless of order or duplicates.
a = (1, 2, 2, 3)
b = (3, 2, 1)
print(set(a) == set(b))


# 7. Find the frequency of 7 in a tuple.
t = (7, 2, 7, 4, 7, 9, 7)
print(t.count(7))


# 8. Find the sum of the first half of a tuple.
t = (2, 4, 6, 8, 10, 12)
s = len(t) // 2
print(sum(t[:s]))


# 9. Find the sum of the second half of a tuple.
t = (2, 4, 6, 8, 10, 12)
s = len(t) // 2
print(sum(t[s:]))


# 10. Rotate a tuple two positions to the right.
t = (1, 2, 3, 4, 5)
print(t[-2:] + t[:-2])


# 11. Rotate a tuple two positions to the left.
t = (1, 2, 3, 4, 5)
k = 2
print(t[k:] + t[:k])


# 12. Find the largest value in a nested tuple.
t = ((10, 20), (50, 40), (30, 60))
print(t[0] + t[1] + t[2])
print(max(t[0] + t[1] + t[2]))


# 13. Combine two nested tuples element-wise without loops.
a = ((1, 2), (3, 4))
b = ((5, 6), (7, 8))

print((a[0] + b[0]), (a[1] + b[1]))


# 14. Sort a tuple of pairs by the second value.
t = ((1, 30), (2, 10), (3, 20))

a = tuple(sorted((
    (t[0][1], t[0]),
    (t[1][1], t[1]),
    (t[2][1], t[2])
)))

a = (a[0][1], a[1][1], a[2][1])
print(a)


# 15. Find the tuple with the greatest length.
t = ((1, 2), (3, 4, 5), (6,))
print(max(t, key=len))


# 16. Find the position of the first occurrence of 5 after index 2.
t = (5, 1, 5, 2, 5, 3)
print(t.index(5, 3))


# 17. Check whether a tuple is a palindrome using slicing.
t = (1, 2, 3, 2, 1)
print(t[0:] == t[::-1])


# 18. Find the total number of elements in a tuple of tuples.
t = ((1, 2, 3), (4, 5), (6, 7, 8, 9))
print(len(t[0]) + len(t[1]) + len(t[2]))

# Alternative approach:
# print(sum(len(x) for x in t))


# 19. Compare two tuples using tuple comparison.
a = (1, 2, 3)
b = (1, 2, 4)

print(a < b)
print(a == b)
print(a > b)


# 20. Find the range (maximum minus minimum).
t = (18, 4, 29, 11, 7)
print(max(t) - min(t))
