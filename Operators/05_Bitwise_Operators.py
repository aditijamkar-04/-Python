
# Bitwise Operators

# Definition:
# Bitwise operators perform operations on the binary representation
# of integers (individual bits).

# Operators:
# &  - Bitwise AND
# |  - Bitwise OR
# ^  - Bitwise XOR
# ~  - Bitwise NOT (Complement)
# >> - Right Shift
# << - Left Shift


# 1. Basic Bitwise Operations

a = 5
b = 3

print("Bitwise AND:", a & b)
print("Bitwise OR:", a | b)
print("Bitwise XOR:", a ^ b)


# 2. Number System Conversion

decimal = 25

binary = bin(decimal)
octal = oct(decimal)
hexa = hex(decimal)

print("Decimal:", decimal)
print("Binary:", binary)
print("Octal:", octal)
print("Hexadecimal:", hexa)


# 3. Binary Representation

# Displays the decimal number using repeated vertical bars.
# This is not a standard bitwise unary operator.

print("Unary:", "|" * decimal)


# 4. Bitwise AND Operator (&)

# Returns 1 when both corresponding bits are 1.

print(17 & 13)

a = 5
b = 6

print(a & b)
print(16 & 12)
print(5 & -5)
print(-5 & 6)


# 5. Bitwise OR Operator (|)

# Returns 1 when at least one corresponding bit is 1.

print(11 | 6)
print(-15 | 9)
print(-22 | -13)


# 6. Bitwise XOR Operator (^)

# Returns 1 when corresponding bits are different.

print(19 ^ -9)
print(-16 ^ -11)
print(16 ^ 11)


# 7. Checking the Last Bit Using AND

# The last bit helps determine whether a number is even or odd.
# Even numbers have last bit 0.
# Odd numbers have last bit 1.

a = 5

print(a & 1 == 0)
print(a & 1 != 0)


# 8. Bitwise AND with Integer Values

print(17 & 13)
print(5 & -5)
print(-5 & 6)


# 9. Integer Conversion

print(int(1011))
