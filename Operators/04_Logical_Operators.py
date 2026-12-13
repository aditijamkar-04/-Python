
# Logical Operators

# Definition:
# Logical operators are used to combine conditional statements.
# They evaluate the truthiness of operands and return results
# based on logical conditions.

# Operators:
# and  - Returns the first falsy operand or the last operand.
# or   - Returns the first truthy operand or the last operand.
# not  - Returns the opposite Boolean value.


# 1. Basic Logical Operations

a = 10
b = 20

print(a > 5 and b > 10)
print(a > 15 or b > 10)
print(not (a > 5))


# 2. Logical AND Operator

# Returns the first falsy operand.
# If all operands are truthy, returns the last operand.

print(10 and 20 and 40)
print(0 and 20 and 40)
print(5 and 3)
print(0 and 2)
print(9 and 0)


# 3. Logical OR Operator

# Returns the first truthy operand.
# If all operands are falsy, returns the last operand.

print(34 or 46 or 1)
print(1 or 2 or 3)
print(0 or 0.0)
print(0 or a)


# 4. Logical NOT Operator

# Returns True if the operand is falsy.
# Returns False if the operand is truthy.

print(not 10)
print(not 0)


# 5. Combining Logical Operators

# Logical operators follow precedence:
# not > and > or

print(not 10 and 20)
print(not 10 or 20)
print(not 10 or 20 or 30)
print(not 10 or 20 or 45 and 67)
print(not 10 or 30 or 56 and 50 and 100)


# 6. Logical Operators with Different Data Types

# AND with different data types

print([1, 2, 3] and 45)
print('py' and 'js')
print(12 and {})

# OR with different data types

print({} and 'hii')
print(0 or a)
