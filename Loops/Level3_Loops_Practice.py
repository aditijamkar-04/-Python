
# 21. Find the Smallest Digit in a Number

n = int(input("Enter a number: "))

# Using While Loop

num = abs(n)
min_digit = 9

if num == 0:
    min_digit = 0
else:
    while num > 0:
        digit = num % 10

        if min_digit > digit:
            min_digit = digit

        num //= 10

print("Smallest Digit:", min_digit)


# Using For Loop

n = int(input("Enter a number: "))

num = abs(n)
min_digit = 9

for i in range(len(str(num))):
    digit = num % 10

    if min_digit > digit:
        min_digit = digit

    num //= 10

print("Smallest Digit:", min_digit)


# 22. Count Even and Odd Digits in a Number

n = int(input("Enter a number: "))

# Using While Loop

num = abs(n)
even = 0
odd = 0

if num == 0:
    even = 1
else:
    while num > 0:
        digit = num % 10

        if digit % 2 == 0:
            even += 1
        else:
            odd += 1

        num //= 10

print("Even Digits:", even)
print("Odd Digits:", odd)


# Using For Loop with Bitwise Operator

n = int(input("Enter a number: "))

num = abs(n)
even = 0
odd = 0

for i in range(len(str(num))):
    digit = num % 10

    if (digit & 1) == 0:
        even += 1
    else:
        odd += 1

    num //= 10

print("Even Digits:", even)
print("Odd Digits:", odd)


# 23. Check Whether a Number is Prime

n = int(input("Enter a number: "))

# Using For Loop

count = 0

for i in range(1, n + 1):
    if n % i == 0:
        count += 1

if count == 2:
    print("Prime Number")
else:
    print("Not a Prime Number")


# Using While Loop

n = int(input("Enter a number: "))

i = 2
is_prime = True

if n <= 1:
    is_prime = False
else:
    while i < n:
        if n % i == 0:
            is_prime = False
            break

        i += 1

if is_prime:
    print("Prime Number")
else:
    print("Not a Prime Number")


# 24. Print All Prime Numbers from 1 to 100

# Using While Loop

n = 2

while n <= 100:
    i = 1
    count = 0

    while i <= n:
        if n % i == 0:
            count += 1

        i += 1

    if count == 2:
        print(n)

    n += 1


# Using For Loop

for n in range(1, 101):
    count = 0

    for i in range(1, n + 1):
        if n % i == 0:
            count += 1

    if count == 2:
        print(n)


# 25. Find the Sum of Prime Numbers from 1 to 100

# Using While Loop

n = 2
total = 0

while n <= 100:
    i = 2
    factors = 0

    while i < n:
        if n % i == 0:
            factors += 1

        i += 1

    if factors == 0:
        total += n

    n += 1

print("Sum of Prime Numbers:", total)


# Using For Loop

total = 0

for n in range(2, 101):
    count = 0

    for i in range(1, n + 1):
        if n % i == 0:
            count += 1

    if count == 2:
        total += n

print("Sum of Prime Numbers:", total)


# 26. Print the Fibonacci Series

n = int(input("Enter number of terms: "))

# Using While Loop

a = 0
b = 1
i = 1

if n < 0:
    print("Enter a non-negative number")
else:
    while i <= n:
        print(a, end=" ")

        a, b = b, a + b
        i += 1

    print()


# Using For Loop

n = int(input("Enter number of terms: "))

a = 0
b = 1

if n < 0:
    print("Enter a non-negative number")
else:
    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b

    print()


# 27. Check Whether a Number Belongs to Fibonacci Series

n = int(input("Enter a number: "))

a = 0
b = 1

while a < n:
    a, b = b, a + b

if n >= 0 and a == n:
    print("Fibonacci Number")
else:
    print("Not a Fibonacci Number")


# Using For Loop

n = int(input("Enter a number: "))

a = 0
b = 1
found = False

if n >= 0:
    for i in range(100):
        if a == n:
            found = True
            break

        a, b = b, a + b

if found:
    print("Fibonacci Number")
else:
    print("Not a Fibonacci Number")


# 28. Print All Factors of a Number

n = int(input("Enter a number: "))

# Using While Loop

num = abs(n)
i = 1

if num == 0:
    print("Every non-zero integer divides zero")
else:
    while i <= num:
        if num % i == 0:
            print(i)

        i += 1


# Using For Loop

n = int(input("Enter a number: "))

num = abs(n)

if num == 0:
    print("Every non-zero integer divides zero")
else:
    for i in range(1, num + 1):
        if num % i == 0:
            print(i)


# 29. Count the Factors of a Number

n = int(input("Enter a number: "))

# Using While Loop

num = abs(n)
i = 1
count = 0

if num == 0:
    print("Zero has infinitely many integer divisors")
else:
    while i <= num:
        if num % i == 0:
            print(i)
            count += 1

        i += 1

    print("Total Factors:", count)


# Using For Loop

n = int(input("Enter a number: "))

num = abs(n)
count = 0

if num == 0:
    print("Zero has infinitely many integer divisors")
else:
    for i in range(1, num + 1):
        if num % i == 0:
            count += 1

    print("Total Factors:", count)


# 30. Check Whether a Number is an Armstrong Number

n = int(input("Enter a number: "))

# Using While Loop

num = n
temp = abs(n)
digits = len(str(temp))
total = 0

if n < 0:
    print("Not an Armstrong Number")
else:
    while temp > 0:
        digit = temp % 10
        total += digit ** digits
        temp //= 10

    if total == num:
        print("Armstrong Number")
    else:
        print("Not an Armstrong Number")


# Using For Loop

n = int(input("Enter a number: "))

temp = abs(n)
digits = len(str(temp))
total = 0

if n < 0:
    print("Not an Armstrong Number")
else:
    for digit in str(temp):
        total += int(digit) ** digits

    if total == n:
        print("Armstrong Number")
    else:
        print("Not an Armstrong Number")
