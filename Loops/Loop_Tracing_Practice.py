
# Assignment 2 - Loops
# Basic Loop Tracing Questions


# 1. Basic For Loop

for i in range(5):
    print(i)


# 2. For Loop with Start and Stop

for i in range(2, 8):
    print(i)


# 3. For Loop with Step Value

for i in range(1, 10, 2):
    print(i)


# 4. Sum of Numbers using For Loop

total = 0

for i in range(5):
    total += i

print(total)


# 5. Product of Numbers using For Loop

product = 1

for i in range(1, 5):
    product *= i

print(product)


# 6. Reverse Counting using For Loop

for i in range(5, 0, -1):
    print(i)


# 7. Square of Numbers

for i in range(4):
    print(i * i)


# 8. Update Variable inside For Loop

x = 10

for i in range(3):
    x += i

print(x)


# 9. Print Even Numbers

for i in range(1, 6):
    if i % 2 == 0:
        print(i)


# 10. Print Hello Multiple Times

for i in range(3):
    print("Hello")


# 11. Basic While Loop

i = 1

while i <= 5:
    print(i)
    i += 1


# 12. Reverse Counting using While Loop

i = 5

while i > 0:
    print(i)
    i -= 2


# 13. Sum of Numbers using While Loop

i = 1
total = 0

while i <= 4:
    total += i
    i += 1

print(total)


# 14. Multiply Variable inside While Loop

i = 1

while i < 10:
    print(i)
    i *= 2


# 15. Divide Variable inside While Loop

i = 8

while i > 1:
    print(i)
    i //= 2


# 16. Update Variable using While Loop

x = 0

while x < 3:
    print(x)
    x += 1


# 17. While Loop with Non-Zero Condition

i = 3

while i:
    print(i)
    i -= 1


# 18. Print Double of Numbers

i = 1

while i < 5:
    print(i * 2)
    i += 1


# 19. Multiply by 2 in Each Iteration

i = 2

while i <= 16:
    print(i)
    i *= 2


# 20. Decrement before Printing

i = 10

while i:
    i -= 3
    print(i)


# 21. Nested For Loop

for i in range(2):
    for j in range(3):
        print(i, j)


# 22. Star Pattern using Nested Loop

for i in range(3):
    for j in range(i):
        print("*", end="")

    print()


# 23. Multiplication Table Pattern

for i in range(1, 4):
    for j in range(1, 4):
        print(i * j, end=" ")

    print()


# 24. Addition using Nested Loops

for i in range(2):
    for j in range(2):
        print(i + j)


# 25. Count Iterations in Nested Loops

count = 0

for i in range(3):
    for j in range(2):
        count += 1

print(count)


# 26. Print Equal Values using Nested Loops

for i in range(3):
    for j in range(3):
        if i == j:
            print(i, j)


# 27. Multiplication using Nested Loops

for i in range(2):
    for j in range(2):
        print(i * j)


# 28. Number Pattern using Nested Loops

for i in range(1, 4):
    for j in range(i):
        print(i, end="")

    print()


# 29. Print Outer and Inner Loop Values

for i in range(3):
    print(i)

    for j in range(2):
        print(j)


# 30. Sum using Nested Loops

total = 0

for i in range(3):
    for j in range(3):
        total += i + j

print(total)
