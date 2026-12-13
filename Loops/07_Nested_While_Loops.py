
# Nested While Loops

# Definition:
# A nested while loop is a while loop inside another while loop.
# The inner loop executes completely for every iteration
# of the outer loop.


# 1. Basic Nested While Loop

i = 1

while i <= 5:
    j = 1

    while j <= 3:
        print(i, j)
        j += 1

    i += 1


# 2. Nested While Loop Without Reinitializing Inner Variable

i = 1
j = 1

while i <= 5:
    while j <= 3:
        print(i, j)
        j += 1

    i += 1

# Note:
# j is initialized only once.
# After the first inner loop finishes, j becomes 4.
# Therefore, the inner loop does not execute again.


# 3. Nested While Loop with if-else

i = 1

while i <= 5:
    j = 1

    while j <= 3:
        if i % 2 == 0:
            print(i + j)
        else:
            print(i * j)

        j += 1

    i += 1


# 4. Nested While Loop with Three Variables

i = 1

while i <= 5:
    j = 1

    while j <= 3:
        k = 2

        while k <= 2:
            print(i, j, k)
            k += 1

        j += 1

    i += 1


# 5. Three Nested While Loops Without Reinitialization

i = 1
j = 1
k = 1

while i <= 5:
    while j <= 3:
        while k <= 2:
            print(i, j, k)
            k += 1

        j += 1

    i += 1

# Note:
# j and k are not reinitialized.
# The inner loops execute only during the first
# applicable iteration of the outer loop.


# 6. Nested While Loop with Bitwise Operators

i = 1

while i <= 10:
    j = 1

    while j <= 5:
        if i % 3 == 0:
            print(i & j + 1)
        else:
            print(i << j + 1)

        j += 1

    i += 1


# 7. Nested While Loop with Multiplication

i = 1

while i <= 5:
    j = 2

    while j <= 10:
        print(i + j - 1)
        j *= 2

    i += 1


# 8. Nested While Loop with Four Variables

i = 1
lst = []

while i <= 10:
    j = 1

    while j <= 5:
        k = 1

        while k <= 3:
            l = 1

            while l <= 2:
                lst.append(i + j + k + l)
                l += 1

            k += 1

        j += 2

    i += 1

print("List:", lst)


# 9. Finding Length of the Generated List

print("Length of list:", len(lst))


# 10. Nested While Loop with Conditions and Bitwise Operators

i = 1

while i <= 10:
    j = 1

    while j <= 5:
        if i % j != 0:
            print(i > j)
        else:
            print(i * j << 2)

        j += 1

    i += 1


# 11. Three Nested While Loops with Multiple Conditions

i = 1

while i <= 10:
    j = 1

    while j <= 8:
        k = 1

        while k <= 5:
            if (i + j) % k != 0:
                print(i << j > 1)
            else:
                print(i * 2 << j + k)

            k += 1

        j += 1

    i += 2


# 12. Finding Pythagorean Triplets Using Nested While Loops

# A Pythagorean triplet satisfies:
# a^2 + b^2 = c^2

i = 1

while i <= 1000:
    j = 2

    while j <= 1000:
        k = 3

        while k <= 1000:
            if (i ** 2 == j ** 2 + k ** 2) or \
               (j ** 2 == i ** 2 + k ** 2) or \
               (k ** 2 == j ** 2 + i ** 2):

                print(i, j, k)

            k += 1

        j += 1

    i += 1

# Note:
# This is a computationally expensive approach.
# Three loops with large ranges require a lot of iterations.
