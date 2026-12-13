
# While Loop with Multiple Conditions

# Definition:
# Multiple conditions can be used inside a while loop
# with logical operators such as and and or.
# Conditional statements can also be nested inside loops.


# 1. While Loop with OR Operator

i = 1
j = 1

while i <= 10 or j <= 10:
    if i + j > 5:
        print(i + j * 2)
    else:
        print("bye")

    i += 1
    j += 1


# 2. While Loop with if-elif-else

i = 1
j = 1

while i <= 10:
    if (i + j) % 2 == 0:
        print(i * 2 + 3 * j)

    elif (i - j) > 0:
        print("bye")

    else:
        print("bye" * 3)

    i += 2


# 3. Nested Conditional Statement Inside a While Loop

i = 1

while i <= 10:
    j = 1
    print(i * j)

    if i % 2 == 0:
        print(i ** j)

    i += 1


# 4. While Loop with AND Operator and Bitwise Shifting

i = 1
j = 1

while i <= 10 and j <= 10:
    if (i + j) % 2 == 0:
        print(i << j)
    else:
        print(i >> j)

    i += 1
    j += 1


# 5. While Loop with Three Variables

i = 1
j = 1
k = 1

while i <= 10 and j <= 10:
    if (i + k) % 2 != 0:
        print(i + j << k)

    elif (i + j) % 2 == 0:
        print(i * j << k)

    else:
        print(i + j + k)

    i += 2
    j += 1
    k += 1


# 6. While Loop with OR Condition and Nested if-elif-else

i = 1
j = 1
k = 1

while i == j or i <= 10:
    print(i > j)

    if i % j != 0:
        print(i << j)

    elif j % k != 0:
        print(j << k)

    else:
        print("hello" * 5)

    i += 2
    j += 2
    k += 1


# 7. Invalid Assignment Statement

# Original invalid statement:
# +i = j = k = 1

# Error: SyntaxError - cannot assign to expression.

# Correct assignment:
i = j = k = 1

i += 1

print(i, j, k)
