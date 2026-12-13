
# Assignment Operators

# Definition:
# Assignment operators are used to assign values to variables
# and update their values using different operations.

# Operators:
# =    Assignment
# +=   Addition assignment
# -=   Subtraction assignment
# *=   Multiplication assignment
# /=   Division assignment
# //=  Floor division assignment
# %=   Modulus assignment
# **=  Exponentiation assignment
# &=   Bitwise AND assignment
# |=   Bitwise OR assignment
# ^=   Bitwise XOR assignment
# >>=  Right shift assignment
# <<=  Left shift assignment


# 1. Simple Assignment Operator (=)

a = 10
print(a)


# 2. Addition Assignment Operator (+=)

x = 10
x += 5
print(x)   # 15


# 3. Subtraction Assignment Operator (-=)

x = 15
x -= 5
print(x)   # 10


# 4. Multiplication Assignment Operator (*=)

x = 15
x *= 10
print(x)   # 150


# 5. Division Assignment Operator (/=)

x = 20
x /= 5
print(x)   # 4.0


# 6. Floor Division Assignment Operator (//=)

x = 17
x //= 5
print(x)   # 3


# 7. Modulus Assignment Operator (%=)

x = 17
x %= 5
print(x)   # 2


# 8. Exponentiation Assignment Operator (**=)

x = 2
x **= 3
print(x)   # 8


# 9. Bitwise AND Assignment Operator (&=)

a = 5
b = 10

b &= 20
print(b)


# Original invalid statement from notebook:
# b and = 20
# Error: SyntaxError - invalid syntax
# Correct operator: &=


# 10. Bitwise OR Assignment Operator (|=)

a = 5
a |= 3
print(a)


# 11. Bitwise XOR Assignment Operator (^=)

a = 5
a ^= 3
print(a)


# 12. Right Shift Assignment Operator (>>=)

a = 10
a >>= 2
print(a)


# 13. Left Shift Assignment Operator (<<=)

a = 10
a <<= 2
print(a)
