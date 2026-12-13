
# 18. Profit and Loss Calculation

# Cost Price (CP): Price at which an item is purchased.
# Selling Price (SP): Price at which an item is sold.
#
# SP > CP : Profit
# CP > SP : Loss
# SP = CP : No profit, no loss

cp = int(input("Enter Cost Price: "))
sp = int(input("Enter Selling Price: "))

if sp > cp:
    print("You booked your profit amount:", sp - cp)
elif cp > sp:
    print("You booked your loss amount:", cp - sp)
else:
    print("No profit, no loss.")


# 19. Electricity Bill Calculation

# Calculate the electricity bill based on units consumed.
#
# Unit Consumption       Charge per Unit
# Up to 199              Rs. 1.20
# 200 to below 400       Rs. 1.50
# 400 to below 600       Rs. 1.80
# 600 and above          Rs. 2.00
#
# Additional Conditions:
# 1. If the bill exceeds Rs. 400, surcharge = 15%.
# 2. Minimum bill amount = Rs. 100.

cusid = int(input("Enter Customer ID: "))
name = input("Enter Customer Name: ")
unit = int(input("Enter Units Consumed: "))

amount = 0
surcharge = 0

if unit <= 199:
    amount = unit * 1.20
elif unit < 400:
    amount = unit * 1.50
elif unit < 600:
    amount = unit * 1.80
else:
    amount = unit * 2.00

if amount > 400:
    surcharge = amount * (15 / 100)
    amount += surcharge

if amount < 100:
    amount = 100

print("\nCustomer ID:", cusid)
print("Customer Name:", name)
print("Units Consumed:", unit)
print("Amount Charges:", amount - surcharge)
print("Surcharge Amount:", surcharge)
print("Net Amount Paid By the Customer:", amount)


# 20. Grade to Description Mapping

grade = input("Select grade (E, V, G, A, F): ").upper()

if grade == 'E':
    print("Excellent")
elif grade == 'V':
    print("Very Good")
elif grade == 'G':
    print("Good")
elif grade == 'A':
    print("Average")
elif grade == 'F':
    print("Fail")
else:
    print("Unknown Grade")


# 21. Day Number to Day Name

day = int(input("Enter day number (1-7): "))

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
    print("Invalid Day Number")


# 22. Digit to Word Conversion

digit = int(input("Enter a digit (0-9): "))

digits = [
    "Zero", "One", "Two", "Three", "Four",
    "Five", "Six", "Seven", "Eight", "Nine"
]

if 0 <= digit <= 9:
    print(digits[digit])
else:
    print("Invalid Digit")


# 23. Month Number to Month Name

month_num = int(input("Enter month number (1-12): "))

months = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

if 1 <= month_num <= 12:
    print(months[month_num - 1])
else:
    print("Invalid Month Number")


# 24. Days in a Month

month = int(input("Enter month number (1-12): "))

if month in (1, 3, 5, 7, 8, 10, 12):
    print("31 Days")
elif month in (4, 6, 9, 11):
    print("30 Days")
elif month == 2:
    print("28 or 29 Days")
else:
    print("Invalid Month Number")


# 25. Geometrical Shapes Area Calculator

print("1. Circle")
print("2. Rectangle")
print("3. Square")
print("4. Triangle")

choice = int(input("Enter your choice: "))

if choice == 1:
    r = float(input("Enter radius: "))
    area = 3.14 * r * r
    print("Area of Circle:", area)

elif choice == 2:
    l = float(input("Enter length: "))
    b = float(input("Enter breadth: "))
    area = l * b
    print("Area of Rectangle:", area)

elif choice == 3:
    s = float(input("Enter side: "))
    area = s * s
    print("Area of Square:", area)

elif choice == 4:
    b = float(input("Enter base: "))
    h = float(input("Enter height: "))
    area = 0.5 * b * h
    print("Area of Triangle:", area)

else:
    print("Invalid Choice")


# 26. Simple Calculation Menu

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter your choice: "))

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if choice == 1:
    print("Addition:", a + b)

elif choice == 2:
    print("Subtraction:", a - b)

elif choice == 3:
    print("Multiplication:", a * b)

elif choice == 4:
    if b != 0:
        print("Division:", a / b)
    else:
        print("Division by zero is not allowed")

else:
    print("Invalid Choice")
