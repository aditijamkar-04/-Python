
# Built-in Functions


# 1. abs()

# Absolute value of a complex number.

print(abs(3 + 4j))


# Absolute value of a negative number.

value = -4

print(abs(value))


# Absolute value of a positive number.

v1 = 5

print(abs(v1))


# 2. all()

# Returns True if all elements are True.
# Returns False if at least one element is False.

lst = [45, 89, 67, 2]

print(all(lst))


lst1 = [3, 4, 5, 6, 78, 0]

print(all(lst1))


lst1 = [False, 45, 67, 90]

print(all(lst1))


# Empty iterable returns True.

lst2 = []

print(all(lst2))


# 3. any()

# Returns True if at least one element is True.
# Returns False if all elements are False.

lst5 = []

print(any(lst5))


lst6 = [3, 4, 5, 6, 7, 8, 0, 0]

print(any(lst6))


# 4. isinstance()

# Checks whether an object belongs to a specified type.

a = 5

print(isinstance(a, int))


a = "mayur"

print(isinstance(a, str))

print(isinstance(a, int))


# 5. isinstance() with a User-defined Class

class sample:
    def __init__(self):
        print("just check")


obj = sample()

print(isinstance(obj, sample))


# 6. isinstance() with Scikit-learn Object

# Requires scikit-learn to be installed.

from sklearn.linear_model import LinearRegression

obj1 = LinearRegression()

print(isinstance(obj1, LinearRegression))


# Check whether a float is an integer.

print(isinstance(56.8, int))


# 7. map()

# map() applies a function to every element
# of an iterable and returns a map object.

def square(x):
    return x ** 2


lst = [3, 4, 5, 6, 7, 8]

result = map(square, lst)

print(list(result))


# 8. filter()

# filter() selects elements for which
# the given function returns True.

lst = [4, 5, 6, 7, 19, 20]

# Original notebook also created a range list.

lst = list(range(-10, 10))

print(lst)


def positive(x):
    return x > 0


res = filter(positive, lst)

print(res)

print(list(res))
