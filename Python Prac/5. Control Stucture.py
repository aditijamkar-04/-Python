"""

Q1. Electricity Bill Calculator
Write a function py() that accepts electricity units consumed and calculates the bill using these conditions:
Units consumed	  Rate per unit
Up to 100 units	  ₹2
101–200 units	    ₹3
Above 200 units	  ₹5
Requirements:
1. Accept units as a function parameter.
2. Calculate the electricity bill using if-elif-else.
3. Return the final bill.
4. Call the function and display the result.

Q2. Student Grade Calculator
Write a function py(marks) using if-elif-else.
Conditions:
Marks	    Grade
90–100	  A
80–89	    B
70–79	    C
60–69	    D
Below 60	Fail
Requirements:
- Accept marks as a parameter named marks.
- Return the appropriate grade.
- If marks are below 0 or above 100, return "Invalid Marks".

Q3. ATM Withdrawal System
Write a function py(balance, amount) using if-elif-else.
Conditions:
1. If withdrawal amount is less than or equal to 0 → "Invalid Amount".
2. If withdrawal amount is greater than balance → "Insufficient Balance".
3. If withdrawal amount is not a multiple of 100 → "Enter amount in multiples of 100".
4. Otherwise, deduct the amount and return the remaining balance.
Example:
- Balance = ₹10,000
- Amount = ₹2,000
- Expected result = ₹8,000

Q4. Number Checker
Write a function py(num) using if-elif-else.
Conditions:
1. If the number is zero → return "Zero".
2. If the number is positive and divisible by 2 → return "Positive Even".
3. If the number is positive and not divisible by 2 → return "Positive Odd".
4. If the number is negative → return "Negative Number".

Q5. Login Authentication System
Write a function py(username, password) using if-elif-else.
Conditions:
1. If username is empty → return "Username cannot be empty".
2. If password is empty → return "Password cannot be empty".
3. If username is "admin" and password is "python123" → return "Login Successful".
4. Otherwise → return "Invalid Username or Password".
Example:
- username = "admin"
- password = "python123"
- Expected result = "Login Successful"

Q6. Discount Eligibility Checker
Write a function py(age, purchase) using if-elif-else.
Conditions:
1. If age is below 18 → "Not Eligible".
2. If purchase amount is below ₹1,000 → "Minimum Purchase Required".
3. If age is 60 or above and purchase is at least ₹1,000 → "30% Discount".
4. Otherwise → "10% Discount".
Example:
- age = 65
- purchase = 2000
- Expected result: "30% Discount"

Advanced 
Q7. 
Banking Transaction & Loan Eligibility System
Write a function py(balance, amount, age, credit_score).
Conditions:
1. If withdrawal amount is less than or equal to 0 → "Invalid Transaction".
2. If withdrawal amount is greater than balance → "Insufficient Balance".
3. Otherwise, calculate the remaining balance.
4. Check loan eligibility using these conditions:
   - Age must be at least 21.
   - Credit score must be at least 700.
   - Remaining balance must be at least ₹10,000.
Return:
- Remaining balance.
- Loan eligibility status ("Eligible" or "Not Eligible").
If the transaction is invalid, return only the appropriate error message.

Q8. 
Employee Bonus & Performance Analyzer
Conditions:
1. If salary is less than or equal to 0 → "Invalid Salary".
2. If experience is less than 1 year → "Not Eligible for Bonus".
3. Otherwise, check performance:
   - Performance = "Excellent" → 20% bonus.
   - Performance = "Good" → 10% bonus.
   - Performance = "Average" → 5% bonus.
   - Any other value → "Invalid Performance".
Return:
- Bonus amount.
- Final salary (salary + bonus).

Q9. 
Electricity Bill with Slab Rates
condition:
First validate:
- Units less than 0 → "Invalid Units".
Calculate the bill using these rates:
Units	                          Rate
First 100 units	                ₹2/unit
Next 100 units (101–200)	      ₹3/unit
Above 200 units	                ₹5/unit
Then apply customer discount:
- "Residential" → 10% discount.
- "Commercial" → 5% discount.
- Any other customer type → "Invalid Customer Type".
Return:
1. Electricity bill before discount.
2. Discount amount.
3. Final bill after discount.

Q10 – Employee Salary & Tax Calculator
Create an Employee Salary Calculator that calculates the annual tax and final salary based on the employee's annual salary and experience.
Requirements:
1. If salary is less than or equal to 0, return "Invalid Salary".
2. If experience is less than 1 year, return "Not Eligible".
3. Calculate tax based on annual salary:
   - Salary up to ₹3,00,000 → No tax.
   - Salary above ₹3,00,000 and up to ₹6,00,000 → 5% tax.
   - Salary above ₹6,00,000 and up to ₹10,00,000 → 10% tax.
   - Salary above ₹10,00,000 → 20% tax.
4. Calculate:
   - Tax amount.
   - Final salary after tax.
"""

#1
def py(units):
    if units <= 100:
        final_bill = units * 2
    elif units <= 200:
        final_bill = units * 3
    else:
        final_bill = units * 5
    return final_bill
units = 150
print(py(units))

#2
def py(marks):
    if marks >= 90:
        Grade = "A"
    elif marks >= 80:
        Grade = "B"
    elif marks >= 70:
        Grade = "C"
    elif marks >= 60:
        Grade = "D"
    else:
        Grade = "Fail"
    return Grade
marks = 80
print(py(marks))

#3
def py(balance, amount):
    if amount <= 0:
        return "Invalid Amount"
    elif amount > balance:
        return "Insufficient Balance"
    elif amount % 100 != 0:
        return "Enter amount in multiples of 100"
    else:
        remaining_balance = balance - amount
        return remaining_balance
balance = 10000
amount = 2000
print(py(balance, amount))

#4
def py(num):
    if num == 0:
        return "Zero"
    elif num > 0 and num % 2 == 0:
        return "Positive Even"
    elif num > 0 and num % 2 != 0:
        return "Positive Odd"
    else:
        return "Negative Number"
num = 15
print(py(num))

#5
def py(username, password):
    if username == "":
        return "Username cannot be empty"
    elif password == "":
        return "Password cannot be empty"
    elif username == "admin" and password == "python123":
        return "Login Successful"
    else:
        return "Invalid Username or Password"
username = "admin"
password = "python123"
print(py(username, password))

#6
def py(age, purchase):
    if age < 18:
        return "Not Eligible"
    elif purchase < 1000:
        return "Minimum Purchase Required"
    elif age >= 60 and purchase >= 1000:
        return "30% Discount"
    else:
        return "10% Discount"
age = 65
purchase = 2000
print(py(age, purchase))

#7
def py(balance, amount, age, credit_score):
    if amount <= 0:
        return "Invalid Transaction"
    elif amount > balance:
        return "Insufficient Balance"
    else:
        remaining_balance = balance - amount
        if age >= 21 and credit_score >= 700:
            if remaining_balance >= 10000:
                status = "Eligible"
            else:
                status = "Not Eligible"
        else:
            status = "Not Eligible"
        return remaining_balance, status
balance = 50000
amount = 15000
age = 25
credit_score = 750
print(py(balance, amount, age, credit_score))

#8
def py(salary, experience, performance):
    if salary <= 0:
        return "Invalid Salary"
    elif experience < 1:
        return "Not Eligible for Bonus"
    else:
        if performance == "Excellent":
            bonus_amount = (salary * 20) / 100
        elif performance == "Good":
            bonus_amount = (salary * 10) / 100
        elif performance == "Average":
            bonus_amount = (salary * 5) / 100
        else:
            return "Invalid Performance"
        final_salary = salary + bonus_amount
        return bonus_amount, final_salary
salary = 30000
experience = 3
performance = "Excellent"
print(py(salary, experience, performance))

#9
def py(units, customer_type):
    if units < 0:
        return "Invalid Units"
    elif units <= 100:
        bill = units * 2
    elif units <= 200:
        bill = (100 * 2) + ((units - 100) * 3)
    else:
        bill = (100 * 2) + (100 * 3) + ((units - 200) * 5)
    if customer_type == "Residential":
        discount = (bill * 10) / 100
    elif customer_type == "Commercial":
        discount = (bill * 5) / 100
    else:
        return "Invalid Customer Type"
    final_bill = bill - discount
    return bill, discount, final_bill
units = 250
customer_type = "Residential"
print(py(units, customer_type))

#10
def py(salary, experience):
    if salary <= 0:
        return "Invalid Salary"
    elif experience < 1:
        return "Not Eligible"
    if salary <= 300000:
        tax = 0
    elif salary <= 600000:
        tax = (salary * 5) / 100
    elif salary <= 1000000:
        tax = (salary * 10) / 100
    else:
        tax = (salary * 20) / 100
    final_sal = salary - tax
    return tax, final_sal
salary = 800000
experience = 3
print(py(salary, experience))
