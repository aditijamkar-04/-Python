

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
