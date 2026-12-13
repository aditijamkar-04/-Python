
# 1. Print Numbers from 1 to 10

# Using While Loop

i = 1

while i <= 10:
    print(i)
    i += 1


# Using For Loop

for i in range(1, 11):
    print(i)


# 2. Print Numbers from 10 to 1

# Using While Loop

i = 10

while i > 0:
    print(i)
    i -= 1


# Using For Loop

for i in range(10, 0, -1):
    print(i)


# 3. Print All Even Numbers from 1 to 20

# Using While Loop

i = 1

while i <= 20:
    if i % 2 == 0:
        print(i)
    i += 1


# Using For Loop

for i in range(1, 21):
    if i % 2 == 0:
        print(i)


# 4. Print All Odd Numbers from 1 to 20

# Using While Loop

i = 1

while i <= 20:
    if i % 2 != 0:
        print(i)
    i += 1


# Using For Loop with Bitwise Operator

for i in range(1, 21):
    if (i & 1) != 0:
        print(i)


# 5. Print Multiplication Table of 5

# Using While Loop

i = 5

while i <= 100:
    print(i)
    i += 5


# Using For Loop

for i in range(1, 11):
    print(5 * i)


# 6. Print Multiplication Table of a User-Entered Number

n = int(input("Enter a number: "))

# Using While Loop

i = 1

while i <= 10:
    print(n * i)
    i += 1


# Using For Loop

n = int(input("Enter a number: "))

for i in range(1, 11):
    print(n * i)


# 7. Find the Sum of Numbers from 1 to 10

# Using While Loop

i = 1
total = 0

while i <= 10:
    total += i
    i += 1

print("Sum:", total)


# Using For Loop

total = 0

for i in range(1, 11):
    total += i

print("Sum:", total)


# 8. Find the Sum of Even Numbers from 1 to 50

# Using While Loop

i = 1
total = 0

while i <= 50:
    if i % 2 == 0:
        total += i
    i += 1

print("Sum of Even Numbers:", total)


# Using For Loop with Bitwise Operator

total = 0

for i in range(1, 51):
    if (i & 1) == 0:
        total += i

print("Sum of Even Numbers:", total)


# 9. Print Each Character of a String

n = input("Enter a string: ")

# Using While Loop

i = 0

while i < len(n):
    print(n[i])
    i += 1


# Using For Loop

n = input("Enter a string: ")

for i in n:
    print(i)


# 10. Count the Number of Characters in a String Using a Loop

n = input("Enter a string: ")

# Using For Loop

count = 0

for i in n:
    count += 1

print("Number of Characters:", count)


# Using While Loop

n = input("Enter a string: ")

i = 0
count = 0

while i < len(n):
    count += 1
    i += 1

print("Number of Characters:", count)
