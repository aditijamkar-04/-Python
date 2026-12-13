
# Comparison (Relational) Operators

# Definition:
# Comparison operators are used to compare two values.
# They return either True or False.

# Operators:
# ==  Equal to
# !=  Not equal to
# >   Greater than
# <   Less than
# >=  Greater than or equal to
# <=  Less than or equal to


# Basic comparison operations

a = 10
b = 5

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)


# Comparison using arithmetic operators

print(4 * 5 // 2 > 45)


# Chained comparison operators

print(5 > 6 > 7 < 7 <= 89)
print(-4 < -5 > -3 == 3 != 5)


# String comparison
# based on their Unicode values.

print('apple' < 'bat')
print('apple' > 'bat')
print('apple' <= 'bat')
print('apple' >= 'bat')
print('apple' == 'bat')
print('apple' != 'bat')
print('apple' < 'app')


# Invalid string comparison
print('apple' < 2)
# Error: TypeError - '<' not supported between instances of 'str' and 'int'


# List comparison

# Lists are compared element by element.

print([1, 2, 3] < [4, 5])


# Tuple comparison

# Tuples are compared element by element.

print((1, 2, 3) < (4, 5))


# Set comparison

# Sets are compared using subset and superset relationships.

print({1, 2, 3} < {4, 5})
print({2} < {1, 2, 3})


# Complex number comparison

# Complex numbers support equality (==) and inequality (!=).
# They do not support relational comparisons (<, >, <=, >=).

print((1 + 2j) == (2 + 1j))
print((1 + 2j) == (1 + 2j))

# Invalid operations
print((1 + 2j) < (2 + 1j))
# Error: TypeError - '<' not supported between instances of 'complex' and 'complex'

print((1 + 2j) > (2 + 1j))
# Error: TypeError - '>' not supported between instances of 'complex' and 'complex'
