
# 1. ATM Withdrawal Validation

balance = float(input("Enter balance: "))
amount = int(input("Enter withdrawal amount: "))

if amount <= 0:
    print("Invalid Amount")
elif amount % 100 != 0:
    print("Amount must be a multiple of 100")
elif amount > balance:
    print("Insufficient Balance")
else:
    balance -= amount
    print("Withdrawal Successful")
    print("Remaining Balance:", balance)


# 2. Calculate Income Tax Based on Salary

salary = float(input("Enter salary: "))

if salary < 0:
    print("Invalid Salary")
elif salary <= 250000:
    tax = 0
elif salary <= 500000:
    tax = salary * (5 / 100)
elif salary <= 1000000:
    tax = salary * (20 / 100)
else:
    tax = salary * (30 / 100)

if salary >= 0:
    print("Tax:", tax)
    print("Remaining Salary:", salary - tax)


# 3. Movie Ticket Pricing

age = int(input("Enter age: "))
student = input("Are you a student? (yes/no): ").lower()

if age < 0:
    print("Invalid Age")
else:
    if age < 5:
        price = 0
    elif age <= 12:
        price = 100
    elif age <= 59:
        price = 200
    else:
        price = 120

    if student == "yes" and price > 0:
        price -= 30

    print("Ticket Price =", price)


# 4. Employee Bonus Calculation

salary = float(input("Enter salary: "))
experience = int(input("Enter experience in years: "))

if salary < 0 or experience < 0:
    print("Invalid Input")
else:
    if salary >= 50000 and experience >= 5:
        bonus = salary * (20 / 100)
    elif salary >= 30000 and experience >= 3:
        bonus = salary * (10 / 100)
    else:
        bonus = salary * (5 / 100)

    print("Bonus:", bonus)
    print("Total Salary:", salary + bonus)


# 5. Password Strength Checker

password = input("Enter password: ")
length = len(password)

if length < 6:
    print("Weak Password")
elif length < 10:
    print("Medium Password")
else:
    print("Strong Password")


# 6. Shopping Eligibility

purchase = int(input("Enter purchase amount: "))
premium = input("Are you a premium member? (yes/no): ").lower()

if purchase < 0:
    print("Invalid Purchase Amount")
else:
    if purchase >= 1000 or premium == "yes":
        delivery_charges = 0
    else:
        delivery_charges = 100

    print("Total Purchase:", purchase + delivery_charges)


# 7. Find the Middle Number Among Three Different Numbers

a = int(input("Enter a: "))
b = int(input("Enter b: "))
c = int(input("Enter c: "))

if (a > b and a < c) or (a < b and a > c):
    print("Middle =", a)
elif (b > a and b < c) or (b < a and b > c):
    print("Middle =", b)
elif (c > a and c < b) or (c < a and c > b):
    print("Middle =", c)
else:
    print("Numbers must be different")


# 8. Validate a Username

username = input("Enter username: ")
length = len(username)

if length >= 5 and username != "" and " " not in username:
    print("Valid Username")
else:
    print("Invalid Username")


# 9. Online Exam Eligibility

attendance = float(input("Enter attendance percentage: "))
fees = input("Are your fees paid? (yes/no): ").lower()
registered = input("Are you registered for the exam? (yes/no): ").lower()

if attendance >= 75 and fees == "yes" and registered == "yes":
    print("Student can take the exam")
else:
    print("Student cannot take the exam")


# 10. E-commerce Order Validation

stock = input("Is product in stock? (yes/no): ").lower()
payment = input("Was payment successful? (yes/no): ").lower()
address = input("Is address available? (yes/no): ").lower()

if stock == "yes" and payment == "yes" and address == "yes":
    print("Order Confirmed")
elif stock != "yes":
    print("Order Rejected: Product out of stock")
elif payment != "yes":
    print("Order Rejected: Payment failed")
else:
    print("Order Rejected: Address unavailable")
