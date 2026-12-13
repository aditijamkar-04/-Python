
# Number Based Problems Using While Loop

# Definition:
# Number-based problems involve extracting and processing
# individual digits of a number using arithmetic operations.
#
# Common operations:
# n % 10  - Extracts the last digit.
# n // 10 - Removes the last digit.


# 1. Sum of Digits of a Number

# Example:
# 123 -> 1 + 2 + 3 = 6

n = int(input("Enter a number: "))

digit = 0
total = 0

while n > 0:
    digit = n % 10
    total += digit
    n //= 10

print("Sum of digits:", total)


# 2. Greatest Digit in a Number

# Example:
# 12642 -> Greatest digit = 6

n = int(input("Enter a number: "))

max_digit = 0

while n > 0:
    digit = n % 10

    if digit > max_digit:
        max_digit = digit

    n //= 10

print("The greatest digit is:", max_digit)


# 3. Invalid Operation on a Tuple

# Tuples are immutable.
# Their elements cannot be changed after creation.

items = (1, 2, 3)

# Invalid operation
items[0] = 10
# Error: TypeError - 'tuple' object does not support item assignment


# 4. Armstrong Number (Three-Digit Number)

# Definition:
# A three-digit Armstrong number is a number equal to
# the sum of the cubes of its digits.
#
# Example:
# 153 = 1^3 + 5^3 + 3^3 = 153

n = int(input("Enter a number: "))

total = 0
temp = n

while temp > 0:
    digit = temp % 10
    total += digit ** 3
    temp //= 10

if total == n:
    print("Armstrong")
else:
    print("Not an Armstrong number")

print("Original number:", n)


# 5. Reverse of a Number

# Example:
# 123 -> 321

n = int(input("Enter a number: "))

rev = 0

while n > 0:
    digit = n % 10
    rev = digit + rev * 10
    n //= 10

print("Reverse:", rev)


# 6. Palindrome Number

# Definition:
# A palindrome number remains the same when its digits
# are reversed.
#
# Example:
# 121 -> Reverse = 121

number = int(input("Enter any number: "))

temp = number
rev = 0

while temp > 0:
    digit = temp % 10
    rev = digit + rev * 10
    temp //= 10

if number == rev:
    print("Palindrome")
else:
    print("Not a palindrome")


# 7. Hailstone Sequence (Incorrect Approach)

# Hailstone rules:
# If n is even: n = n // 2
# If n is odd:  n = 3 * n + 1
# Stop when n becomes 1.

# Original incorrect code:
# n = int(input("Enter a number: "))
# even_n = 0
# odd_n = 0
#
# while n != 1:
#     even_n = n // 2
#     odd_n = 3 * n + 1
#
# print(n)

# Error: The value of n is never updated.
# The while loop becomes infinite for n != 1.


# 8. Hailstone Sequence (Correct Approach)

n = int(input("Enter a positive number: "))

while n > 1:
    if n % 2 == 0:
        n //= 2
        print(n)
    else:
        n = 3 * n + 1
        print(n)
