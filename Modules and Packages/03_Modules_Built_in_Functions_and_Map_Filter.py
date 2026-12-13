
# Modules and Packages
# 18th September 2026


# 1. Math Module

import math

# Mathematical constant
print(math.pi)

# Factorial
print(math.factorial(5))

# Ceiling
print(math.ceil(7.4))

# Floor
print(math.floor(7.4))

# Square root
print(math.sqrt(64))

# Trigonometric functions
# Note: math.sin() and math.cos() accept radians, not degrees.

print(math.sin(30))
print(math.cos(0))
print(math.cos(120))


# 2. OS Module

import os

# Execute system commands.
# These commands are platform-dependent.
# Their availability depends on the operating system and PATH.

# os.system("chrome")
# os.system("windowsmediaplayer")
# os.system("notepad")


# 3. Datetime Module

import datetime

# Current date and time

print(datetime.datetime.now())


# 4. Installing and Importing an External Package

# Run this command in the terminal, not inside a Python script:
# pip install timepass

# The following examples work only if the timepass package
# is installed and provides the mentioned functions.

# import timepass
# print(timepass.add(4, 5))
# print(timepass.div(5, 6))


# 5. abs() Function

# Absolute value of a complex number
print(abs(3 + 4j))

value = -4

print(abs(value))

v1 = 5

print(abs(v1))


# 6. all() Function

# Returns True if all elements are True.
# For numbers, zero is treated as False.

lst = [45, 89, 67, 2]

print(all(lst))

lst1 = [3, 4, 5, 6, 78, 0]

print(all(lst1))

lst1 = [False, 45, 67, 90]

print(all(lst1))

lst2 = []

# all() returns True for an empty iterable.
print(all(lst2))


# 7. any() Function

lst5 = []

# any() returns False for an empty iterable.
print(any(lst5))

lst6 = [3, 4, 5, 6, 7, 8, 0, 0]

print(any(lst6))


# 8. isinstance() Function

a = 5

print(isinstance(a, int))

a = "mayur"

print(isinstance(a, str))

print(isinstance(a, int))


# 9. Create a Class and Check Object Type

class Sample:
    def __init__(self):
        print("just check")


obj = Sample()

print(isinstance(obj, Sample))


# 10. Check Object Type Using Scikit-learn

# Scikit-learn is an external library.
# Install it using: pip install scikit-learn

# from sklearn.linear_model import LinearRegression
#
# obj1 = LinearRegression()
#
# print(isinstance(obj1, LinearRegression))


# 11. Check Integer Type

print(isinstance(56.8, int))


# 12. map() Function

# map() applies a function to every element of an iterable.

def square(x):
    return x ** 2


lst = [3, 4, 5, 6, 7, 8]

result = map(square, lst)

print(list(result))


# 13. filter() Function

# Create a list of numbers from -10 to 9.

lst = list(range(-10, 10))

print(lst)


# Function to check positive numbers.

def positive(x):
    return x > 0


res = filter(positive, lst)

# filter() returns an iterator.
print(list(res))
