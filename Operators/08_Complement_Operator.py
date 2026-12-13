
# Complement Operator

# Definition:
# The bitwise complement operator (~) reverses all bits
# of an integer.
#
# Formula:
# ~n = -(n + 1)


# 1. Bitwise Complement Operator (~)

print(~-7)
print(~(~-7))
print(~5)
print(~15)


# 2. Combining Bitwise Operators

# Operator precedence:
# ~  - Complement
# << - Left shift
# >> - Right shift
# &  - AND
# ^  - XOR
# |  - OR

print(~5 & 6 | -7 ^ 1)
print(-7 & -8 ^ 5 | -7 & 1)


# 3. Right Shift Operator (>>)

# Shifts the bits of a number to the right.
# Each right shift by one position is similar to floor division by 2
# for positive integers.

print(10 >> 4)
print(5 >> 3)
print(40 >> 3)
print(80 >> 6)
print(-80 >> 6)
print(-20 >> 2)


# Invalid operations
print(80 >> -6)
# Error: ValueError - negative shift count

print(-80 >> -6)
# Error: ValueError - negative shift count


# 4. Left Shift Operator (<<)

# Shifts the bits of a number to the left.
# Each left shift by one position multiplies the number by 2.

print(10 << 2)
print(10 << 5)
print(-10 << 3)
print(-20 << 3)


# 5. Combining Shift and Bitwise Operators

print(3 ^ 3 ^ ~8 >> 1 << 2)
