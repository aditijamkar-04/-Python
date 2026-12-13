
# While Loop Problem Solving

# Definition:
# Problem solving using while loops involves repeating
# calculations until a given condition becomes False.
# It is useful for calculating sums, products, factorials,
# combinations and other mathematical operations.


# 1. Sum of First N Natural Numbers

# Formula:
# Sum = 1 + 2 + 3 + ... + n

number = int(input("Enter the number: "))

i = 1
total = 0

while i <= number:
    total += i
    i += 1

print("Sum:", total)


# 2. Product of First N Natural Numbers (Factorial)

# Formula:
# n! = 1 * 2 * 3 * ... * n

number = int(input("Enter the number: "))

i = 1
product = 1

while i <= number:
    product *= i
    i += 1

print("Factorial:", product)


# 3. Sum of Even Numbers from 1 to N

number = int(input("Enter the number: "))

i = 1
even_sum = 0

while i <= number:
    if i & 1 == 0:
        even_sum += i

    i += 1

print("Sum of even numbers:", even_sum)


# 4. Difference Between the Sum of Even and Odd Numbers

number = int(input("Enter any number: "))

i = 1
even_sum = 0
odd_sum = 0

while i <= number:
    if i & 1 == 0:
        even_sum += i
    else:
        odd_sum += i

    i += 1

print("Even sum:", even_sum)
print("Odd sum:", odd_sum)

difference = even_sum - odd_sum

if difference < 0:
    print("Difference:", -difference)
else:
    print("Difference:", difference)


# 5. Calculate nCr (Combination)

# Formula:
# nCr = n! / (r! * (n-r)!)

n = int(input("Enter n: "))
r = int(input("Enter r: "))

n_fact = 1
r_fact = 1
n_minus_r = n - r
n_minus_r_fact = 1

i = 1
j = 1
k = 1

while i <= n:
    n_fact *= i
    i += 1

while j <= r:
    r_fact *= j
    j += 1

while k <= n_minus_r:
    n_minus_r_fact *= k
    k += 1

if n >= 0 and 0 <= r <= n:
    nCr = n_fact // (r_fact * n_minus_r_fact)
    print("nCr:", nCr)
else:
    print("Invalid input. Ensure n >= 0 and 0 <= r <= n.")
