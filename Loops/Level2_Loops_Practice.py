
# 11. Count Vowels in a String

n = input("Enter a string: ")

# Using While Loop

i = 0
count = 0

while i < len(n):
    ch = n[i].lower()

    if ch in "aeiou":
        count += 1

    i += 1

print("Number of Vowels:", count)


# Count Vowels and Consonants Using For Loop

n = input("Enter a string: ")

vow = 0
con = 0

for ch in n.lower():
    if ch in "aeiou":
        vow += 1
    elif ch.isalpha():
        con += 1

print("Vowels:", vow)
print("Consonants:", con)


# 12. Print Numbers Divisible by 5 Between 1 and 100

# Using While Loop

i = 1

while i <= 100:
    if i % 5 == 0:
        print(i)

    i += 1


# Using For Loop

for i in range(1, 101):
    if i % 5 == 0:
        print(i)


# 13. Find the Factorial of a Number

n = int(input("Enter a number: "))

# Using While Loop

i = 1
fact = 1

if n < 0:
    print("Factorial is not defined for negative numbers")
else:
    while i <= n:
        fact *= i
        i += 1

    print("Factorial:", fact)


# Using For Loop

n = int(input("Enter a number: "))

fact = 1

if n < 0:
    print("Factorial is not defined for negative numbers")
else:
    for i in range(1, n + 1):
        fact *= i

    print("Factorial:", fact)


# 14. Print Squares of Numbers from 1 to 10

# Using While Loop

i = 1

while i <= 10:
    print(i ** 2)
    i += 1


# Using For Loop

for i in range(1, 11):
    print(i ** 2)


# 15. Print Cubes of Numbers from 1 to 10

# Using While Loop

i = 1

while i <= 10:
    print(i ** 3)
    i += 1


# Using For Loop

for i in range(1, 11):
    print(i ** 3)


# 16. Count Digits in a Number

n = int(input("Enter a number: "))

# Using While Loop

num = abs(n)
count = 0

if num == 0:
    count = 1
else:
    while num > 0:
        num //= 10
        count += 1

print("Number of Digits:", count)


# Using For Loop

n = input("Enter a number: ")

count = 0

for i in n:
    if i.isdigit():
        count += 1

print("Number of Digits:", count)


# 17. Find the Sum of Digits of a Number

n = int(input("Enter a number: "))

# Using While Loop

num = abs(n)
total = 0

while num > 0:
    digit = num % 10
    total += digit
    num //= 10

print("Sum of Digits:", total)


# Using For Loop

n = input("Enter a number: ")

total = 0

for digit in n:
    if digit.isdigit():
        total += int(digit)

print("Sum of Digits:", total)


# 18. Reverse a Number

n = int(input("Enter a number: "))

# Using While Loop

num = abs(n)
rev = 0

while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num //= 10

if n < 0:
    rev = -rev

print("Reversed Number:", rev)


# Using For Loop

n = int(input("Enter a number: "))

num = abs(n)
rev = 0

for i in range(len(str(num))):
    digit = num % 10
    rev = rev * 10 + digit
    num //= 10

if n < 0:
    rev = -rev

print("Reversed Number:", rev)


# 19. Check Whether a Number is a Palindrome

# A palindrome number reads the same forward and backward.

n = int(input("Enter a number: "))

original = n
num = abs(n)
rev = 0

while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num //= 10

print("Reversed Number:", rev)

if original >= 0 and original == rev:
    print("Palindrome")
else:
    print("Not Palindrome")


# Using For Loop

n = int(input("Enter a number: "))

original = n
num = abs(n)
rev = 0

for i in range(len(str(num))):
    digit = num % 10
    rev = rev * 10 + digit
    num //= 10

print("Reversed Number:", rev)

if original >= 0 and original == rev:
    print("Palindrome")
else:
    print("Not Palindrome")


# 20. Find the Largest Digit in a Number

n = int(input("Enter a number: "))

# Using While Loop

num = abs(n)
max_digit = 0

while num > 0:
    digit = num % 10

    if max_digit < digit:
        max_digit = digit

    num //= 10

print("Largest Digit:", max_digit)


# Using For Loop

n = int(input("Enter a number: "))

num = abs(n)
max_digit = 0

for i in range(len(str(num))):
    digit = num % 10

    if max_digit < digit:
        max_digit = digit

    num //= 10

print("Largest Digit:", max_digit)


# Using Nested For Loop

n = int(input("Enter a number: "))

num = abs(n)
max_digit = 0

while num > 0:
    digit = num % 10

    for i in [digit]:
        if max_digit < digit:
            max_digit = digit

    num //= 10

print("Largest Digit:", max_digit)
