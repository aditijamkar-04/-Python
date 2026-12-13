
# 1. Equality Check

# Accept two integers and check whether they are equal or not.

# Original Code Error:
# n1 = int(input("Enter First Number: "))
# n2 = int(input("Enter Second Number: "))
# if num1 == num2:
#     print("Number1 and Number2 are equal")

# Error: NameError
# Variables are declared as n1 and n2, but num1 and num2 are used.

n1 = int(input("Enter First Number: "))
n2 = int(input("Enter Second Number: "))

if n1 == n2:
    print("Number1 and Number2 are equal")
else:
    print("Number1 and Number2 are not equal")


# 2. Even or Odd Check

# A number is even if its last binary bit is 0.
# Bitwise AND (&) checks the last bit.

a = int(input("Enter any number: "))

if (a & 1) == 0:
    print(a, "is an even integer")
else:
    print(a, "is an odd integer")


# 3. Positive or Negative Check

# Positive number: Greater than 0
# Negative number: Less than 0

a = int(input("Enter any number: "))

if a > 0:
    print(a, "is a positive number")
elif a < 0:
    print(a, "is a negative number")
else:
    print("The number is zero")


# 4. Leap Year Determination

# A year is a leap year if:
# 1. It is divisible by 400, OR
# 2. It is divisible by 4 but not divisible by 100.

a = int(input("Enter the year: "))

if (a % 4 == 0 and a % 100 != 0) or (a % 400 == 0):
    print(a, "is a leap year.")
else:
    print(a, "is not a leap year.")


# 5. Voting Eligibility

# A person is eligible to vote if their age is 18 or above.

a = int(input("Enter your age: "))

if a >= 18:
    print("Congratulations! You are eligible for casting your vote.")
else:
    print("Sorry! You are not eligible for casting your vote.")


# 6. Signum Function Implementation

# Signum function:
# Positive number -> 1
# Zero            -> 0
# Negative number -> -1

m = int(input("Enter number: "))

if m > 0:
    print("The value of n = 1")
elif m == 0:
    print("The value of n = 0")
else:
    print("The value of n = -1")


# 7. Height Categorization

# Categorize a person's height in centimeters.

h = int(input("Enter height: "))

if h < 150:
    print("The person is dwarf")
elif h > 180:
    print("The person is tall")
else:
    print("The person is average height")
