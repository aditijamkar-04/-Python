
# 1. Find the second occurrence of 20 in a tuple.
t = (10, 20, 30, 20, 40)
print(t.index(20, 2))


# 2. Find the average of a tuple.
t = (10, 20, 30, 40, 50)
print(sum(t))

avg = sum(t) / len(t)
print(avg)


# 3. Find the second-largest distinct number.
t = (10, 50, 20, 50, 30)
r = tuple(sorted(set(t)))
print(r)

if len(r) >= 2:
    print(r[-2])
else:
    print("Second-largest distinct value does not exist.")


# 4. Remove duplicates from a tuple.
t = (1, 2, 2, 3, 3, 4)
print(tuple(sorted(set(t))))


# 5. Merge two tuples and sort the result.
t1 = (1, 2, 3)
t2 = (5, 4, 6)
print(tuple(sorted(t1 + t2)))


# 6. Extract elements at even indices.
t = (10, 20, 30, 40, 50, 60)
print(t[::2])
print(t[1::2])  # For odd indices


# 7. Swap the first and last elements.
t = (1, 2, 3, 4)

# print((t[-1],) + t[1:-1] + (t[0],))

lst = list(t)
lst[0], lst[-1] = lst[-1], lst[0]
print(tuple(lst))


# 8. Unpack a tuple into three variables.
a, b, c = (100, 200, 300)
print(a, b, c)


# 9. Unpack the first value and collect the rest.
a, *b = (1, 2, 3, 4, 5)  # Extended unpacking
print(a)
print(tuple(b))


# 10. Find common elements of two tuples.
a = (1, 2, 3, 4)
b = (3, 4, 5, 6)
print(tuple(sorted(set(a) & set(b))))


# 11. Find elements in the first tuple but not the second.
a = (1, 2, 3, 4)
b = (3, 4, 5)
print(tuple(sorted(set(a) - set(b))))


# 12. Check whether every element is even.
t = (2, 4, 6)
print(all(x % 2 == 0 for x in t))


# 13. Convert a nested tuple into a single tuple without loops.
t = ((1, 2), (3, 4))
print(t[0] + t[1])


# 14. Find the number of elements in a nested tuple.
t = ((1, 2), (3, 4), (5, 6))
print(len(t))


# 15. Sort words alphabetically.
t = ('banana', 'apple', 'cherry')
print(tuple(sorted(t)))


# 16. Find the smallest and largest values together.
t = (5, 6, 7, 8, 9, 22, 3, 2, 5, 3)
print(min(t), max(t))
