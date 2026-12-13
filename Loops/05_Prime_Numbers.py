
# Prime and Armstrong Numbers

# Definition:
# Prime number:
# A prime number is a number greater than 1 that has
# exactly two factors: 1 and itself.
#
# Armstrong number:
# A three-digit Armstrong number is equal to the sum
# of the cubes of its digits.


# 1. Prime Number (Incorrect Approach - 1)

n = int(input("Enter a number: "))
i = 2

while i < n:
    if n % 1 != 0:
        print("Not a prime number")

    i += 1
else:
    print("Prime")

# Error:
# Every integer is divisible by 1.
# Therefore, n % 1 != 0 is always False.
# This logic incorrectly identifies many numbers as prime.


# 2. Prime Number (Incorrect Approach - 2)

# Original invalid code:
#
# n = int(input("Enter a number: "))
# i = 2
#
# while i < n:
#     if n % 1 != 0:
#         print("Not a prime number")
#     i += 1
#     else:
#         print("Prime")

# Error: SyntaxError - invalid syntax.
# The else is incorrectly indented.
# It cannot appear after the while body in this position.


# 3. Prime Number (Correct Approach)

n = int(input("Enter a number: "))

if n <= 1:
    print("Not prime")
else:
    i = 2

    while i < n:
        if n % i == 0:
            print("Not prime")
            break

        i += 1

    else:
        print("Prime")

# The while-else block executes only if the loop finishes
# without encountering a break.


# 4. Print Prime Numbers Within a Given Range

a = int(input("Lower limit: "))
b = int(input("Upper limit: "))

num = a

while num <= b:
    if num > 1:
        i = 2
        is_prime = True

        while i < num:
            if num % i == 0:
                is_prime = False
                break

            i += 1

        if is_prime:
            print(num)

    num += 1


# 5. Print Three-Digit Armstrong Numbers Within a Given Range

# Constraint:
# This program checks only three-digit Armstrong numbers.
#
# Example:
# 153 = 1^3 + 5^3 + 3^3

a = int(input("Lower limit: "))
b = int(input("Upper limit: "))

num = a

while num <= b:
    if 100 <= num <= 999:
        total = 0
        temp = num

        while temp > 0:
            digit = temp % 10
            total += digit ** 3
            temp //= 10

        if total == num:
            print(num)

    num += 1
