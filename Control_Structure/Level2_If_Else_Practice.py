
# 1. Check Whether a Number is Positive, Negative, or Zero

n = int(input("Enter a number: "))

if n < 0:
    print("Negative")
elif n > 0:
    print("Positive")
else:
    print("Zero")


# 2. Display Grade Based on Marks

marks = int(input("Enter marks: "))

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
elif marks >= 40:
    print("Grade D")
else:
    print("Grade F")


# 3. Find the Greater of Two Numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print("a is greater")
elif b > a:
    print("b is greater")
else:
    print("Both are equal")


# 4. Check Age Category

age = int(input("Enter your age: "))

if age <= 12:
    print("Child")
elif age <= 19:
    print("Teenager")
elif age <= 59:
    print("Adult")
else:
    print("Senior Citizen")


# 5. Create a Simple Calculator

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
    print("Result:", a + b)
elif operator == "-":
    print("Result:", a - b)
elif operator == "*":
    print("Result:", a * b)
elif operator == "/":
    if b != 0:
        print("Result:", a / b)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid operator")


# 6. Check Whether a Character is a Vowel or Consonant

ch = input("Enter a character: ").lower()

if ch in "aeiou" and len(ch) == 1 and ch.isalpha():
    print("Vowel")
elif len(ch) == 1 and ch.isalpha():
    print("Consonant")
else:
    print("Invalid character")


# 7. Check Whether a Character is a Vowel or Consonant (Using Membership Operator)

ch = input("Enter a character: ").lower()

if ch in "aeiou" and len(ch) == 1 and ch.isalpha():
    print("Vowel")
elif len(ch) == 1 and ch.isalpha():
    print("Consonant")
else:
    print("Invalid character")


# 8. Display the Day Based on a Number

day = int(input("Enter day number: "))

if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
elif day == 3:
    print("Wednesday")
elif day == 4:
    print("Thursday")
elif day == 5:
    print("Friday")
elif day == 6:
    print("Saturday")
elif day == 7:
    print("Sunday")
else:
    print("Invalid day")


# 9. Check Whether a Number is Divisible by Both 3 and 5

num = int(input("Enter a number: "))

if num % 3 == 0 and num % 5 == 0:
    print("Divisible by both 3 and 5")
else:
    print("Not divisible by both")


# 10. Find the Largest of Two Numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print(a, "is largest")
elif b > a:
    print(b, "is largest")
else:
    print("Both are equal")


# 11. Check Login Credentials

username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "1234":
    print("Login Successful")
else:
    print("Invalid Credentials")
