
# Exceptional Handling


# 1. Types of Errors

# Error:
# An unexpected event that disturbs the normal flow of a program.
#
# Three main types of errors:
#
# 1. Syntax Error:
#    Error caused by not following Python syntax rules.
#    Example:
#    print("hello)
#
# 2. Logical Error:
#    Program executes, but produces incorrect output.
#
# 3. Runtime Error (Exception):
#    Error that occurs during program execution.
#
# Examples:
# ZeroDivisionError
# TypeError
# ValueError
# IndexError
# KeyError
# RecursionError
# MemoryError
#
# Exception Handling Blocks:
#
# try:
#     Risky code
#
# except:
#     Handling code
#
# finally:
#     Cleanup code that executes whether an exception occurs or not.


# 2. Syntax Error Example

# INVALID SYNTAX:
# print("hello)

# Correct syntax:
print("hello")


# 3. Logical Error Example

age = int(input("Enter your age: "))

# Original logic was incorrect:
# if age < 18:
#     print("adult")
# else:
#     print("child")

# Corrected logic:
if age >= 18:
    print("Adult")
else:
    print("Child")


# 4. Runtime Error Example

# ZeroDivisionError
# print(10 / 0)


# 5. Division Using User Input

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# print(a / b)


# 6. TypeError Example

# print("a" + 12)


# 7. Import Math Module

import math


# 8. Memory-Intensive Factorial Example

# This may consume substantial resources.
# math.factorial(100000)


# 9. Recursive Function

def recursion(x, y):
    if x == 0:
        return 0
    else:
        return 1 + recursion(x - y, y)


# INVALID: Negative input causes recursion to continue
# without reaching the base condition.
# recursion(-6, 2)

print(recursion(6, 2))


# 10. TypeError Example

# print("a" + 7)


# 11. ValueError Example

# int("abs")


# 12. IndexError Example

lst = [3, 4, 5, 6, 6]

# INVALID: Index 7 does not exist.
# print(lst[7])


# 13. KeyError Example

dict1 = {
    "abc": 101,
    "pqr": 102
}

# INVALID: Key "xyz" does not exist.
# print(dict1["xyz"])


# 14. MemoryError Example

# This attempts to create an extremely large list.
# It may exhaust system memory.
# a = [1] * (10 ** 10)


# 15. Segmentation Fault Example

# import ctypes
#
# DANGEROUS: This can crash the Python process.
# Do not execute this example.
# ctypes.string_at(0)


# 16. Factorial Resource-Intensive Example

# math.factorial(100000)


# 17. Basic try-except Example

try:
    print(10 / 0)

except:
    print("Cannot divide by zero")


# 18. Handle Division by Zero

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print(a / b)

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Please enter valid numbers")


# 19. Another Division Example

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print(a / b)

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Invalid input")


# 20. Nested try-except

try:
    print("hello")
    print("bye")
    print(10 / 0)

    try:
        print("try this")
        print(5 / 0)

    except ZeroDivisionError:
        print("Cannot divide by zero")

except ZeroDivisionError:
    print("Handling it")


# 21. Multiple except Blocks

try:
    print("hello")
    print(5 / 0)

except ZeroDivisionError:
    print("Cannot divide by zero")

except IndexError:
    print("Index error")


# 22. Handle IndexError

try:
    print("hello")
    lst = [1, 2, 3]
    print(lst[9])

except IndexError:
    print("Index does not exist")


# 23. Nested Exception Handling

try:
    print("hello")

    try:
        print("bye")

        try:
            print("bbye")
            print(10 / 0)

        except ZeroDivisionError:
            print("Cannot divide by zero 1")

    except Exception:
        print("Cannot divide by zero 2")

except Exception:
    print("Cannot divide by zero 3")


# 24. Handle ValueError

# Original example used int(input()).
# Invalid numeric input raises ValueError.

try:
    a = int(input("Enter a number: "))

except ValueError:
    print("Please enter a valid integer")


# 25. Handle KeyError

try:
    dict1 = {
        "abc": 101,
        "pqr": 102
    }

    print(dict1["xyz"])

except KeyError:
    print("Key does not exist")


# 26. Handle IndexError

try:
    lst = [2, 3, 4, 4, 4]

    print(lst[9])

except IndexError:
    print("Index does not exist")


# 27. Handle ValueError

try:
    h = int("abc")

    print(h)

except ValueError:
    print("Cannot convert the value into an integer")


# 28. Handle FileNotFoundError

try:
    with open("hi.txt", "r") as f1:
        print(f1.read())

except FileNotFoundError:
    print("File not found")


# 29. finally Block: No Exception

try:
    print(10 / 2)

except ZeroDivisionError:
    print("Cannot divide by zero")

finally:
    print("Finally block will always execute")


# 30. finally Block: Exception Occurs

try:
    print(10 / 0)

except ZeroDivisionError:
    print("Cannot divide by zero")

finally:
    print("Finally block will always execute")
