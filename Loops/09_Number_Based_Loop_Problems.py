
# 1. Find the Largest and Smallest Digit in a Number

n = int(input("Enter a number: "))

num = abs(n)

largest = 0
smallest = 9

if num == 0:
    largest = smallest = 0
else:
    while num > 0:
        digit = num % 10

        if digit > largest:
            largest = digit

        if digit < smallest:
            smallest = digit

        num //= 10

print("Largest digit:", largest)
print("Smallest digit:", smallest)


# 2. Reverse a Number using While Loop

n = int(input("Enter a number: "))

num = abs(n)
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num //= 10

if n < 0:
    reverse = -reverse

print("Reverse:", reverse)


# 3. Product of Digits using While Loop

n = int(input("Enter a number: "))

num = abs(n)
product = 1

if num == 0:
    product = 0
else:
    while num > 0:
        digit = num % 10
        product *= digit
        num //= 10

print("Product of digits:", product)


# 4. Sum of Digits using While Loop

n = int(input("Enter a number: "))

num = abs(n)
total = 0

while num > 0:
    digit = num % 10
    total += digit
    num //= 10

print("Sum of digits:", total)


# 5. Sum of Digits using For Loop

n = int(input("Enter a number: "))

num = abs(n)
total = 0

for i in range(len(str(num))):
    digit = num % 10
    total += digit
    num //= 10

print("Sum of digits:", total)
