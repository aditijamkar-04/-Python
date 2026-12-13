
# Arithmetic Operators

# Definition:
# Arithmetic operators are used to perform mathematical operations
# such as addition, subtraction, multiplication, division, etc.

# Operators:
# +   Addition
# -   Subtraction
# *   Multiplication
# /   Division
# //  Floor Division
# %   Modulus
# **  Exponentiation


# 1. Addition Operator (+)

# Definition:
# Addition operator is used to add two values.
#Basic Arithmetic Operations

a = 10
b = 3

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)


# Operator Precedence and Expressions
print(3 * 5 % 3 * 5 + 9 * 6 - 4 + 1)
print(45 % 2 % 4 * 5 - 5 + 4 + 6 - 2 * 2**3)
print(45 - 5 * 6 * 5 * 2 + 5 // 4 % 3**2)

# Boolean addition
print(True + True)
print(False + True)
print(True + False)
print(False + False)

# String addition
print('py' + 'ds')

# Complex number addition
print((2 + 3j) + (3 + 2j))

# Invalid operations
print({1, 2, 3} + {1, 2, 3})
# Error: TypeError - unsupported operand type(s) for +: 'set' and 'set'

print({1: 2} + {3: 4})
# Error: TypeError - unsupported operand type(s) for +: 'dict' and 'dict'

print('abc' + 10)
# Error: TypeError - can only concatenate str (not "int") to str


# 2. Subtraction Operator (-)

# Definition:
# Subtraction operator is used to subtract one value from another.

print(2 - 3)
print(4.2 - 3)
print(4.6 - 6)

# Complex number subtraction
print((1 - 2j) - (4 - 7j))
print((1 + 9j) - (5j - 5 + 3))

# Boolean subtraction
print(True - True)
print(False - True)
print(True - False)
print(False - False)

# Invalid operations
print('py' - 'js')
# Error: TypeError - unsupported operand type(s) for -: 'str' and 'str'

print([1, 2, 3] - [4, 5, 6])
# Error: TypeError - unsupported operand type(s) for -: 'list' and 'list'

# Set difference
print({1, 2, 3, 4, 5, 6} - {10, 2, 12})
print({2, 3, 5, 9} - {1, 2, 3, 4})

print({1: 2} - {3: 4})
# Error: TypeError - unsupported operand type(s) for -: 'dict' and 'dict'


# 3. Multiplication Operator (*)

# Definition:
# Multiplication operator is used to multiply two values.
# It can also repeat strings, lists and tuples.

print(2 * 3)
print(1.2 * 3.1)

# Complex numbers
print((1 + 2j) * 3)
print((1 + 2j) * (3 + 6j))

# String repetition
print('py' * 5)

# List repetition
print([1, 2, 3] * -1)
print([1, 2, 3] * 0)
print([1, 2, 3] * 1)

# Tuple repetition
print((4, 5, 6) * 3)

# Boolean multiplication
print(True * True)
print(True * False)
print(False * False)

# Invalid operations
print({1, 2, 3} * 2)
# Error: TypeError - unsupported operand type(s) for *: 'set' and 'int'

print({1: 2} * {2: 3})
# Error: TypeError - unsupported operand type(s) for *: 'dict' and 'dict'


# 4. Division Operator (/)

# Definition:
# Division operator is used to divide one value by another.
# It returns the quotient as a float.

print(15 / 2)
print(15.6 / 4)
print((1 + 2j) / 2)
print((1 - 3j) / 3)

# Boolean division
print(True / True)
print(False / True)

# Invalid operations
print(True / False)
# Error: ZeroDivisionError - division by zero

print(False / False)
# Error: ZeroDivisionError - division by zero

print('str' / 2)
# Error: TypeError - unsupported operand type(s) for /: 'str' and 'int'

print((1, 2, 3) / 2)
# Error: TypeError - unsupported operand type(s) for /: 'tuple' and 'int'

print([1, 2, 3] / 2)
# Error: TypeError - unsupported operand type(s) for /: 'list' and 'int'

print({1, 2, 3} / 2)
# Error: TypeError - unsupported operand type(s) for /: 'set' and 'int'

print({1: 2} / {3: 4})
# Error: TypeError - unsupported operand type(s) for /: 'dict' and 'dict'


# 5. Floor Division Operator (//)

# Definition:
# Floor division operator divides two values and returns
# the quotient rounded down to the nearest integer.

print(15 // 2)
print(15.6 // 4)

# Complex number floor division
print((1 + 2j) // 2)
# Error: TypeError - floor division not supported for complex numbers

# Boolean floor division
print(True // True)
print(False // True)

print(True // False)
# Error: ZeroDivisionError - integer division or modulo by zero


# 6. Modulus Operator (%)

# Definition:
# Modulus operator returns the remainder after division.

print(15 % 2)
print(15.6 % 4)

# Complex number modulus
print((1 + 2j) % 2)
# Error: TypeError - unsupported operand type(s) for %: 'complex' and 'int'

# Boolean modulus
print(True % True)
print(False % True)

print(True % False)
# Error: ZeroDivisionError - integer modulo by zero


# 7. Exponentiation Operator (**)

# Definition:
# Exponentiation operator is used to calculate the power
# of one number raised to another number.

# Integers
print(2 ** 3)
print(-2 ** 3)
print(-2 ** -3)
print(2 ** -3)

# Floats
print(5.1 ** 2)
print(-5.1 ** 2)
print(5.1 ** -2)
print(-5.1 ** -2)

# Complex numbers
print((1 + 2j) ** 3)
print(-(1 + 2j) ** 3)
print((1 + 2j) ** -3)
print(-(1 + 2j) ** -3)
