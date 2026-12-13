
# Predefined Functions
# 19th September 2026


# 1. reduce() Function

from functools import reduce

n = [1, 2, 3, 4, 5]

# Product of all elements
product = reduce(lambda x, y: x * y, n)

print(product)


# 2. reduce() with a Normal Function

lst = [2, 3, 4, 5, 6, 7]

import numpy as np

a = np.array(lst)

# Sum of squares using NumPy
print(np.sum(a ** 2))


def function(x, y):
    return x * y


# Product of all elements
print(reduce(function, lst))


# 3. Sum of Squares Using map() and reduce()

def fun1(x):
    return x ** 2


result = list(map(fun1, lst))

print(result)


def fun2(x, y):
    return x + y


print(reduce(fun2, result))


# 4. Sum of Even Numbers Using filter() and reduce()

def even(x):
    return x % 2 == 0


result = list(filter(even, lst))

print(result)

ans = reduce(fun2, result)

print(ans)


# 5. enumerate() Function

lst = [3, 4, 5, 6, 788, 90]

# Default starting index is 0.
for k, v in enumerate(lst):
    print(k, v)


# Starting index as 100
for k, v in enumerate(lst, start=100):
    print(k, v)


print(lst[0])

# Index 100 is out of range.
# print(lst[100])


# enumerate() requires an integer starting index.
# Invalid:
# for k, v in enumerate(lst, start="A"):
#     print(k, v)


# 6. enumerate() with a Set

s = {3, 4, 5, 6, 7, 8, 9}

for index, value in enumerate(s, start=0):
    print(index, value)

# Sets do not guarantee positional indexing.
# enumerate() gives iteration counters, not set indexes.


# 7. Manual Implementation of enumerate()

lst = [2, 3, 4, 5, 6, 7, 8]

index = 0

for i in lst:
    print(index, i)
    index += 1


# 8. lambda Function

double = lambda x: 2 * x

print(double(5))


# 9. filter() Using lambda

lst = [3, 4, 5, 6, 7, 8, 9]

ans = list(filter(lambda x: x % 2 == 0, lst))

print(ans)


# 10. map() Using lambda

ans1 = list(map(lambda x: x ** 2, lst))

print(ans1)


# 11. Greatest of Two Numbers Using lambda

greatest = lambda a, b: a if a > b else b

print(greatest(5, 4))


# 12. Greatest of Three Numbers Using lambda

greatest = lambda a, b, c: (
    a if a > b and a > c
    else b if b > c
    else c
)

print(greatest(4, 2, 6))


# 13. Sorting Strings by Length Using lambda

lst1 = ["apple", "key", "banana", "cat"]

lst1.sort(key=lambda x: len(x))

print(lst1)


# 14. Dictionary Sorting by Value

dict1 = {
    "abc": 45,
    "pqr": 77,
    "uvw": 12,
    "xyz": 23
}

# Dictionary does not have a sort() method.
# sorted() is used with dict.items().

result = dict(sorted(dict1.items(), key=lambda x: x[1]))

print(result)


# 15. Convert List of Tuples into Dictionary

data = [
    ("abc", 45),
    ("pqr", 77),
    ("uvw", 12),
    ("xyz", 23)
]

dict2 = dict(data)

print(dict2)


# 16. Sort List of Tuples by Second Element

data.sort(key=lambda x: x[1])

print(data)
