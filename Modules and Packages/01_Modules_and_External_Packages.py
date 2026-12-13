
# Modules and Packages
# 18th September 2026


# 1. Import Math Module

import math

print(math.pi)

print(math.factorial(5))

print(math.ceil(7.4))

print(math.floor(7.4))

print(math.sqrt(64))


# 2. Trigonometric Functions

# Note: math.sin() and math.cos() accept angles in radians,
# not degrees.

print(math.sin(30))

print(math.cos(0))

print(math.cos(120))


# To convert degrees into radians, use math.radians().

print(math.sin(math.radians(30)))

print(math.cos(math.radians(120)))


# 3. Import OS Module

import os

# os.system() executes a command in the operating system.

# These commands depend on the operating system
# and the installed application names.

# os.system("chrome")
# os.system("windowsmediaplayer")
# os.system("notepad")

# Example: Open Notepad on Windows.

# os.system("notepad")


# 4. Import Datetime Module

import datetime

print(datetime.datetime.now())


# 5. Install and Import an External Package

# Run this command in the terminal, not inside a Python file:
# pip install timepass

# After installing the package, import it.

# import timepass

# print(timepass.add(4, 5))
# print(timepass.div(5, 6))

# Note:
# These examples require the timepass package
# and the add() and div() functions to be available in it.


# 6. Import Scikit-learn Package

# Install if required:
# pip install scikit-learn

from sklearn.linear_model import LinearRegression

obj1 = LinearRegression()

print(obj1)
print(isinstance(obj1, LinearRegression))
