
# Python Functions
# 3. Function-Based Mathematical and Number Problems


# 1. Find Mean and Standard Deviation of First N Natural Numbers

def find_mean_and_sd(n):

    total = 0

    for i in range(1, n + 1):
        total += i

    mean = total / n

    variance = 0

    for i in range(1, n + 1):
        variance += (i - mean) ** 2

    variance /= n

    sd = variance ** 0.5

    return mean, sd


n = int(input("Enter a number: "))

if n > 0:
    mean, sd = find_mean_and_sd(n)

    print("Mean:", mean)
    print("Standard Deviation:", sd)
else:
    print("Enter a positive number.")


# 2. Sum of Squares of First N Natural Numbers

def sum_of_squares(n):

    total = 0

    for i in range(1, n + 1):
        total += i ** 2

    return total


n = int(input("Enter a number: "))

if n >= 0:
    result = sum_of_squares(n)
    print("Sum of squares:", result)
else:
    print("Enter a non-negative number.")


# 3. Check Whether a Number is Perfect or Not

def is_perfect(n):

    divisor_sum = 0

    for i in range(1, n):
        if n % i == 0:
            divisor_sum += i

    if n == divisor_sum:
        return True
    else:
        return False


n = int(input("Enter a number: "))

if n > 0:
    if is_perfect(n):
        print("Perfect number")
    else:
        print("Not a perfect number")
else:
    print("Enter a positive number.")


# 4. Print All Divisors of a Number

def print_divisors(n):

    for i in range(1, n + 1):
        if n % i == 0:
            print(i)


n = int(input("Enter a number: "))

if n > 0:
    print("Divisors:")
    print_divisors(n)
else:
    print("Enter a positive number.")


# 5. Calculate Factorial of a Number

def factorial(n):

    fact = 1

    for i in range(1, n + 1):
        fact *= i

    return fact


n = int(input("Enter a number: "))

if n >= 0:
    print("Factorial:", factorial(n))
else:
    print("Factorial is not defined for negative integers.")


# 6. Check Whether a Number is a Strong Number or Not

def factorial(n):

    fact = 1

    for i in range(1, n + 1):
        fact *= i

    return fact


def is_strong_number(number):

    num = number
    total = 0

    while num > 0:
        digit = num % 10

        total += factorial(digit)

        num //= 10

    return number == total


n = int(input("Enter a number: "))

if n >= 0:
    if is_strong_number(n):
        print("Strong number")
    else:
        print("Not a strong number")
else:
    print("Enter a non-negative number.")
