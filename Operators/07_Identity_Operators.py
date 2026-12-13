
# Identity Operators

# Definition:
# Identity operators are used to check whether two variables
# refer to the same object in memory.
# They return either True or False.

# Operators:
# is      - Returns True if both variables refer to the same object.
# is not  - Returns True if both variables refer to different objects.


# 1. Identity Operator (is) with Lists

a = [1, 2]
b = a
c = [1, 2]

print(a is b)
print(a is c)
print(a == c)


# 2. Difference Between is and ==

a = [1, 2]
b = [1, 2]

# == checks whether values are equal.
print(a == b)

# is checks whether both variables refer to the same object.
print(a is b)


# 3. Identity Operator with Integers

a = 5
b = 5

print(a is b)


# 4. Checking Object Identity Using id()

# id() returns the identity of an object during its lifetime.

a = 5
b = 5

print(id(a))
print(id(b))


# 5. Identity with Larger Integers

a = 257
b = 257

print(a is b)

# Integer object caching and identity behaviour can depend
# on the Python implementation and execution environment.
# Do not depend on 'is' for comparing numeric values.


# 6. Identity with Arithmetic Expressions

a = 10
b = 20

print(2 * a is b)

