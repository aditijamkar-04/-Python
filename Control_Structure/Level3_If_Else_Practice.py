
# 1. Find the Largest Among Three Numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print(a, "is largest")
elif b >= a and b >= c:
    print(b, "is largest")
else:
    print(c, "is largest")


# 2. Check Whether a Year is a Leap Year

year = int(input("Enter the year: "))

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not a Leap Year")


# 3. Check Whether a Triangle is Valid

a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))

if a + b > c and a + c > b and b + c > a:
    print("Valid Triangle")
else:
    print("Invalid Triangle")


# 4. Determine the Type of Triangle

a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))

if a + b > c and a + c > b and b + c > a:
    if a == b and b == c:
        print("Equilateral Triangle")
    elif a == b or b == c or a == c:
        print("Isosceles Triangle")
    else:
        print("Scalene Triangle")
else:
    print("Invalid Triangle")


# 5. Calculate Electricity Bill

units = int(input("Enter units: "))

if units < 0:
    print("Invalid Units")
elif units <= 100:
    bill = units * 5
    print("Bill =", bill)
elif units <= 200:
    bill = units * 7
    print("Bill =", bill)
else:
    bill = units * 10
    print("Bill =", bill)


# 6. Calculate Discount Based on Purchase Amount

amount = float(input("Enter purchase amount: "))

if amount < 0:
    print("Invalid Purchase Amount")
else:
    if amount >= 5000:
        discount = amount * 0.20
    elif amount >= 3000:
        discount = amount * 0.15
    elif amount >= 1000:
        discount = amount * 0.10
    else:
        discount = 0

    final_amount = amount - discount

    print("Discount =", discount)
    print("Final Amount =", final_amount)


# 7. Check Whether a Number is a 1-Digit, 2-Digit, 3-Digit, or 4+ Digit Number

num = abs(int(input("Enter a number: ")))

if num <= 9:
    print("1-Digit Number")
elif num <= 99:
    print("2-Digit Number")
elif num <= 999:
    print("3-Digit Number")
else:
    print("4 or More Digit Number")


# 8. Calculate Student Result

Eng = int(input("Enter English Marks: "))
Phy = int(input("Enter Physics Marks: "))
Maths = int(input("Enter Maths Marks: "))

total = Eng + Phy + Maths
percentage = total / 3

if Eng >= 40 and Phy >= 40 and Maths >= 40:
    print("Passed")
else:
    print("Failed")

print("Total:", total)
print("Percentage:", percentage)


# 9. Check Whether a Person Can Get a Driving License

age = int(input("Enter age: "))

if age >= 18:
    print("Person can get a driving license")
else:
    print("Person cannot get a driving license")


# 10. Check a Number's Divisibility

n = int(input("Enter a number: "))

if n % 2 == 0 and n % 3 == 0:
    print("Divisible by both 2 and 3")
elif n % 2 == 0:
    print("Divisible only by 2")
elif n % 3 == 0:
    print("Divisible only by 3")
else:
    print("Divisible by neither 2 nor 3")
