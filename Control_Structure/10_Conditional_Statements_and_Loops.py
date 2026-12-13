
# 1. Simple If Statement

a = int(input("Enter a number: "))

if a > 5:
    print("Hello")

print("Bye")


# 2. Check Even or Odd Using Bitwise Operator

a = int(input("Enter a number: "))

if a & 1 == 0:
    print("Even Number")
else:
    print("Odd Number")


# 3. Check Even or Odd Using If-Else

a = int(input("Enter a number: "))

if a % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# 4. Check Pythagorean Triplet

a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))

if a > 0 and b > 0 and c > 0:
    if a**2 + b**2 == c**2 or \
       a**2 + c**2 == b**2 or \
       b**2 + c**2 == a**2:
        print("Pythagorean Triplet")
    else:
        print("Not a Pythagorean Triplet")
else:
    print("Sides must be positive")


# 5. Check Point Inside, Outside or On the Circle

x = float(input("Enter x coordinate: "))
y = float(input("Enter y coordinate: "))
radius = float(input("Enter radius: "))

if radius < 0:
    print("Invalid Radius")
else:
    distance = (x**2 + y**2)**0.5

    if distance < radius:
        print("Point is Inside the Circle")
    elif distance > radius:
        print("Point is Outside the Circle")
    else:
        print("Point is On the Circle")


# 6. Find the Quadrant of a Point

x = float(input("Enter x coordinate: "))
y = float(input("Enter y coordinate: "))

if x > 0 and y > 0:
    print("First Quadrant")
elif x < 0 and y > 0:
    print("Second Quadrant")
elif x < 0 and y < 0:
    print("Third Quadrant")
elif x > 0 and y < 0:
    print("Fourth Quadrant")
elif x == 0 and y == 0:
    print("Origin")
else:
    print("Point Lies on an Axis")


# 7. Check Leap Year - Incorrect Approach

# Original incorrect logic:
# year = int(input("Enter year: "))
# if year / 400 == 0 or year / 4 == 0 and year / 100 != 0:
#     print("Leap Year")
# else:
#     print("Not a Leap Year")

# Problem:
# Division (/) gives quotient.
# Modulus (%) checks the remainder.


# 8. Check Leap Year - Correct Approach

year = int(input("Enter year: "))

if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not a Leap Year")


# 9. Select a Number Based on Numeric Range

number = int(input("Enter a number: "))

if number > 5 and number < 10:
    print("Number is between 5 and 10")
elif number > 10 and number < 20:
    print("Number is between 10 and 20")
elif number > 20 and number < 30:
    print("Number is between 20 and 30")
elif number > 30 and number < 40:
    print("Number is between 30 and 40")
else:
    print("Number does not belong to the given ranges")


# 10. Find the Greatest Among Four Numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
d = int(input("Enter fourth number: "))

if a >= b and a >= c and a >= d:
    print("Greatest Number:", a)
elif b >= a and b >= c and b >= d:
    print("Greatest Number:", b)
elif c >= a and c >= b and c >= d:
    print("Greatest Number:", c)
else:
    print("Greatest Number:", d)


# 11. Electricity Bill Calculation

customer_id = input("Enter Customer ID: ")
customer_name = input("Enter Customer Name: ")
units = int(input("Enter Electricity Units: "))

if units < 0:
    print("Invalid Units")
else:
    if units <= 199:
        amount = units * 1.20
    elif units <= 399:
        amount = units * 1.50
    elif units <= 599:
        amount = units * 1.80
    else:
        amount = units * 2.00

    surcharge = 0

    if amount > 400:
        surcharge = amount * 0.15

    total_bill = amount + surcharge

    if total_bill < 100:
        total_bill = 100

    print("\nElectricity Bill")
    print("Customer ID:", customer_id)
    print("Customer Name:", customer_name)
    print("Units Consumed:", units)
    print("Amount:", amount)
    print("Surcharge:", surcharge)
    print("Total Bill:", total_bill)


# 12. Temperature Classification

temperature = float(input("Enter temperature: "))

if temperature < 0:
    print("Freezing")
elif temperature < 10:
    print("Very Cold")
elif temperature < 20:
    print("Cold")
elif temperature < 30:
    print("Normal")
elif temperature < 40:
    print("Hot")
else:
    print("Very Hot")


# 13. Nested If Statement - Divisibility Check

a = int(input("Enter a number: "))

if a % 10 == 0:
    print("Number is divisible by 10")

    if a % 5 == 0:
        print("Number is also divisible by 5")
else:
    print("Number is not divisible by 10")


# 14. Find the Number of Days in a Month

month = int(input("Enter month number (1-12): "))
year = int(input("Enter year: "))

if month == 1 or month == 3 or month == 5 or \
   month == 7 or month == 8 or month == 10 or month == 12:
    print("31 Days")

elif month == 4 or month == 6 or month == 9 or month == 11:
    print("30 Days")

elif month == 2:
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        print("29 Days")
    else:
        print("28 Days")

else:
    print("Invalid Month")


# 15. While Loop - Print Hello 100 Times

i = 1

while i <= 100:
    print("Hello")
    i += 1


# 16. Understand the Order of If-Elif Conditions

x = 10

# Original incorrect order:
# if x > 5:
#     print("A")
# elif x > 8:
#     print("B")
# else:
#     print("C")

# Problem:
# When x = 10, x > 5 is already True.
# Therefore, the second condition is never checked.

# Correct order:

if x > 8:
    print("B")
elif x > 5:
    print("A")
else:
    print("C")
