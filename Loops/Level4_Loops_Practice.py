
# 31. Print Increasing Star Pattern

n = int(input("Enter number of rows: "))

# Using While Loop

i = 1

while i <= n:
    print("*" * i)
    i += 1


# Using For Loop

n = int(input("Enter number of rows: "))

for i in range(1, n + 1):
    print("*" * i)


# 32. Print Decreasing Star Pattern

n = int(input("Enter number of rows: "))

# Using While Loop

i = n

while i >= 1:
    print("*" * i)
    i -= 1


# Using For Loop

n = int(input("Enter number of rows: "))

for i in range(n, 0, -1):
    print("*" * i)


# 33. Print Increasing Number Pattern (Column Numbers)

n = int(input("Enter number of rows: "))

# Using While Loop

i = 1

while i <= n:
    j = 1

    while j <= i:
        print(j, end="")
        j += 1

    print()
    i += 1


# Using For Loop

n = int(input("Enter number of rows: "))

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end="")

    print()


# 34. Print Increasing Number Pattern (Row Number)

n = int(input("Enter number of rows: "))

# Using While Loop

i = 1

while i <= n:
    j = 1

    while j <= i:
        print(i, end="")
        j += 1

    print()
    i += 1


# Using For Loop

n = int(input("Enter number of rows: "))

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(i, end="")

    print()


# 35. Print Decreasing Number Pattern (Descending Numbers)

n = int(input("Enter number of rows: "))

# Using For Loop

for i in range(n, 0, -1):
    for j in range(i, 0, -1):
        print(j, end="")

    print()


# Using While Loop

n = int(input("Enter number of rows: "))

i = n

while i >= 1:
    j = i

    while j >= 1:
        print(j, end="")
        j -= 1

    print()
    i -= 1


# 36. Print Decreasing Number Pattern (Ascending Numbers)

n = int(input("Enter number of rows: "))

# Using For Loop

for i in range(n, 0, -1):
    for j in range(1, i + 1):
        print(j, end="")

    print()


# Using While Loop

n = int(input("Enter number of rows: "))

i = n

while i >= 1:
    j = 1

    while j <= i:
        print(j, end="")
        j += 1

    print()
    i -= 1


# 37. Print Square Star Pattern

n = int(input("Enter size of square: "))

# Using While Loop

i = 1

while i <= n:
    j = 1

    while j <= n:
        print("*", end="")
        j += 1

    print()
    i += 1


# Using For Loop

n = int(input("Enter size of square: "))

for i in range(n):
    for j in range(n):
        print("*", end="")

    print()


# 38. Print Right-Aligned Increasing Star Pattern

n = int(input("Enter number of rows: "))

# Using While Loop

i = 1

while i <= n:
    print(" " * (n - i) + "*" * i)
    i += 1


# Using For Loop with Nested Loops

n = int(input("Enter number of rows: "))

for i in range(1, n + 1):

    for j in range(n - i):
        print(" ", end="")

    for j in range(i):
        print("*", end="")

    print()


# Using For Loop with String Multiplication

n = int(input("Enter number of rows: "))

for i in range(1, n + 1):
    print(" " * (n - i) + "*" * i)


# 39. Print Pyramid Pattern

n = int(input("Enter number of rows: "))

# Using For Loop

for i in range(1, n + 1):
    print(" " * (n - i) + "*" * i + "*" * (i - 1))


# Using While Loop

n = int(input("Enter number of rows: "))

i = 1

while i <= n:
    print(" " * (n - i) + "*" * i + "*" * (i - 1))
    i += 1
