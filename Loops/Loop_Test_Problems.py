
# Python
# Test 1 - Loop Practice


# Q1. Rotate a String to the Right K Times

text = input("Enter a string: ")
k = int(input("Enter rotation count: "))

if text:
    k = k % len(text)

    for i in range(k):
        text = text[-1] + text[:-1]

print("Rotated String:", text)


# Q2. Find Product of Digits of a Number

n = int(input("Enter a number: "))
n = abs(n)

product = 1

if n == 0:
    product = 0
else:
    while n > 0:
        digit = n % 10
        product *= digit
        n //= 10

print("Product of Digits:", product)


# Q3. Toggle Binary Bits and Convert to Decimal

n = int(input("Enter a non-negative number: "))

if n < 0:
    print("Enter a non-negative number")
else:
    binary = bin(n)[2:]
    toggled_binary = ""

    for digit in binary:
        if digit == "0":
            toggled_binary += "1"
        else:
            toggled_binary += "0"

    result = int(toggled_binary, 2)

    print("Original Binary:", binary)
    print("Toggled Binary:", toggled_binary)
    print("Decimal Result:", result)


# Q4. Generate Collatz Sequence

n = int(input("Enter a positive number: "))

if n <= 0:
    print("Enter a positive number")
else:
    print("Collatz Sequence:", end=" ")

    while n != 1:
        print(n, end=", ")

        if n % 2 != 0:
            n = n * 3 + 1
        else:
            n = n // 2

    print(1)


# Q5. Find Largest and Smallest Digits of a Number

n = int(input("Enter a number: "))
n = abs(n)

max_digit = 0
min_digit = 9

if n == 0:
    max_digit = 0
    min_digit = 0
else:
    while n > 0:
        digit = n % 10

        if digit > max_digit:
            max_digit = digit

        if digit < min_digit:
            min_digit = digit

        n //= 10

print("Largest Digit:", max_digit)
print("Smallest Digit:", min_digit)


# Q6. Check Whether a Year is a Leap Year

year = int(input("Enter a year: "))

if year <= 0:
    print("Invalid year")
elif year % 400 == 0:
    print("Leap Year")
elif year % 100 == 0:
    print("Not a Leap Year")
elif year % 4 == 0:
    print("Leap Year")
else:
    print("Not a Leap Year")


# Q7. Print All Prime Numbers Between A and B

a = int(input("Enter starting number: "))
b = int(input("Enter ending number: "))

if a > b:
    print("Starting number must be less than or equal to ending number")
else:
    print("Prime Numbers:")

    for n in range(max(2, a), b + 1):
        divisor_count = 0

        for i in range(1, n + 1):
            if n % i == 0:
                divisor_count += 1

        if divisor_count == 2:
            print(n, end=" ")
