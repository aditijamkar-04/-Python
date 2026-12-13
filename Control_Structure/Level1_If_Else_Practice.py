
# 1. Check Whether a Number is Positive or Negative

num = int(input("Enter a number: "))

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")


# 2. Check Whether a Number is Even or Odd

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")


# 3. Check Whether a Person is Eligible to Vote

age = int(input("Enter your age: "))

if age >= 18:
    print("Person is eligible to vote")
else:
    print("Person is not eligible to vote")


# 4. Check Whether a Number is Greater Than 100

num = int(input("Enter a number: "))

if num > 100:
    print("Greater than 100")
else:
    print("Not greater than 100")


# 5. Check Whether Two Numbers are Equal

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a == b:
    print("Equal")
else:
    print("Not Equal")


# 6. Check Whether a Student Passed or Failed

marks = int(input("Enter marks: "))

if marks == 100:
    print("Best")
elif marks >= 40:
    print("Pass")
else:
    print("Fail")


# 7. Check Whether a Number is Zero or Non-Zero

num = int(input("Enter a number: "))

if num == 0:
    print("Zero")
else:
    print("Non-Zero")


# 8. Check Whether a Person is a Minor or Adult

age = int(input("Enter your age: "))

if age < 18:
    print("Minor")
else:
    print("Adult")


# 9. Check Whether a Number is Divisible by 5

num = int(input("Enter a number: "))

if num % 5 == 0:
    print("Divisible by 5")
else:
    print("Not Divisible by 5")


# 10. Check Whether the Temperature is Hot or Normal

temp = float(input("Enter temperature: "))

if temp > 30:
    print("Hot")
else:
    print("Normal")
