
# Modules, OS and File Operations


# 1. Math Module

import math

print(math.factorial(5))
print(math.pi)
print(math.sin(30))
print(math.cos(0))
print(math.sqrt(16))


# 2. Time Module

import time

# Current time in seconds since the epoch.
print(time.time())


# 3. Datetime Module

from datetime import datetime

print(datetime.now())


# 4. OS Module

import os

# These commands depend on the operating system.
# Uncomment to execute on a compatible system.

# os.system("chrome")
# os.system("notepad")


# 5. Taking User Input

inp = input("Enter your input: ")

print(inp)


# 6. Execute a Command Based on User Input

inp = input("Enter your question: ")

if "chrome" in inp.lower():
    # Platform-dependent command.
    os.system("chrome")


# 7. Reading a File

# The file must exist in the current working directory.

with open("new_file.txt", "r") as f:
    print(f.read())


# 8. Removing a File

# This permanently deletes the file.
# Make sure the file is no longer needed before running.

# os.remove("new_file.txt")
