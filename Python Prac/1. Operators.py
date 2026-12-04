"""
1. "return is used to send a result back from a function so that it can be stored or reused elsewhere in the program. 
print() is used to display information on the screen. A function can return a value without printing anything."

2. 
"""


"""
Question 1 — Real-life problem
Imagine you're working in a shop.
A customer purchases some products. You need to calculate the total bill.

Write a Python program using a function that:
1. Accepts the price of one product.
2. Accepts the quantity purchased.
3. Calculates the total bill.
4. Returns the final amount.
5. Displays the result by calling the function.
Example:
Suppose:
- Price of one product = ₹50
- Quantity purchased = 4

Question 2 — Level 1
Real-life scenario: Shopping discount

A shopkeeper wants to calculate the discount given to a customer.
Write a Python program using a function that:
1. Accepts the original product price.
2. Accepts the discount percentage.
3. Calculates the discount amount.
4. Returns the final price after subtracting the discount.

Question 3: Chocolate Distribution 🍫
Imagine you have a chocolate shop.
You have some chocolates and want to distribute them equally among children.

Write a Python program using a function that:
1. Accepts the total number of chocolates.
2. Accepts the number of children.
3. Calculates how many chocolates will remain after equal distribution.
4. Returns the remaining chocolates.

4. Real-life scenario: Electricity Bill ⚡
An electricity company charges customers based on the number of units consumed.

Write a Python program using a function that:
1. Accepts the electricity units consumed.
2. Accepts the price per unit.
3. Calculates the total electricity bill.
4. Returns the total bill.

Question 5: ATM Cash Withdrawal 🏧
Imagine you're developing a simple ATM application.
A customer wants to withdraw money from their bank account. The ATM only distributes ₹500 notes.

Write a Python program using a function that:
1. Accepts the withdrawal amount.
2. Calculates how many ₹500 notes are required.
3. Calculates how much money remains after distributing those notes.
4. Returns both results.

Question 6. Electricity Bill with Additional Charges ⚡
Imagine an electricity company calculates a customer's bill using the following rules:
1. Accept the electricity units consumed.
2. Accept the price per unit.
3. Calculate the basic bill.
4. Add a fixed service charge of ₹50.
5. Calculate the final bill.
6. Return both the basic bill and final bill.

Question 7. Employee Salary Calculator 💰
Imagine you're developing an employee payroll system.

An employee receives a monthly basic salary. The company provides:
- House Rent Allowance (HRA): 20% of basic salary.
- Dearness Allowance (DA): 10% of basic salary.
- Professional Tax: ₹200.
Write a Python program using a function that:
1. Accepts the basic salary.
2. Calculates HRA.
3. Calculates DA.
4. Calculates gross salary (Basic + HRA + DA).
5. Calculates net salary (Gross salary − Professional Tax).
6. Returns both gross salary and net salary.

Question 8: Mobile Data Usage Calculator 📱

A telecom company calculates a customer's remaining data.
- Total data available: 50 GB
- Data consumed: 18 GB
- Extra data purchased: 5 GB
Write a function that:
1. Accepts total data, consumed data, and extra data as parameters.
2. Calculates the remaining data.
3. Returns both:
   - Remaining data
   - Total data available after the extra purchase
   
Question 9:Bill Calculator 🛒
An online shopping website calculates the final amount a customer must pay.
Suppose:
- Product price = ₹2,500
- Quantity = 3
- Discount = 10%
- Delivery charge = ₹100
Write a function that accepts all four values and calculates:
1. Total price before discount.
2. Discount amount.
3. Final bill after discount and delivery charge.

Question 10:Bank Account Balance Calculator 🏦
A customer has an initial bank balance of ₹20,000.

During the month:
- Deposited amount = ₹5,000
- Withdrawn amount = ₹3,000
- Bank maintenance fee = ₹150
Your task:
Write a function that accepts these four values and returns:
1. Total deposited balance.
2. Total withdrawn amount including the maintenance fee.
3. Final bank balance.

"""

#1
def customer_purchase(product_price, quality_purchase):
    total_bill = product_price * quality_purchase
    return total_bill

product_price = 50
quality_purchase = 4
print(customer_purchase(product_price, quality_purchase))

#2
def shopping_discount(price, discount):
    discount_amount = (price * discount) / 100
    final_price = price - discount_amount
    return final_price
price = 1000
discount = 10
print(shopping_discount(price, discount))

#3
def Chocolate_Distribution(total_no_choco, no_of_children):
    after_equal_distribution = total_no_choco % no_of_children
    return after_equal_distribution

total_no_choco = 17
no_of_children = 5
print(Chocolate_Distribution(total_no_choco, no_of_children))

#4
def Electricity_Bill(Units_consumed, Price_per_unit):
    total_bill = Units_consumed * Price_per_unit
    return total_bill

Units_consumed = 150
Price_per_unit = 6
print(Electricity_Bill(Units_consumed, Price_per_unit))

#5
def ATM_Cash_Withdrawal(Withdrawal_amount):
    Number_of_500_notes_required = Withdrawal_amount // 500
    remaining_money = Withdrawal_amount - (Number_of_500_notes_required * 500)
    return Number_of_500_notes_required, remaining_money

Withdrawal_amount= 2800
print(ATM_Cash_Withdrawal(Withdrawal_amount))

#6
def Electricity_Bill(Units_consumed, Price_per_unit, service_charge):
    basic_bill = Units_consumed * Price_per_unit
    final_bill = basic_bill + service_charge
    return basic_bill, final_bill

Units_consumed = 120
Price_per_unit = 8
service_charge = 50
print(Electricity_Bill(Units_consumed, Price_per_unit, service_charge))

#7
def Employee_Salary_Calculator(Basic_Salary,Professional_Tax):
    HRA=(Basic_Salary/20)*100
    DA=(Basic_Salary/10)*100
    gross_salary=Basic_Salary+HRA+DA
    net_sal=gross_salary-Professional_Tax
    return gross_salary, net_sal

Basic_Salary=30000
Professional_Tax=200.
print(Employee_Salary_Calculator(Basic_Salary,Professional_Tax))

#8
def Mobile_Data_Usage_Calculator(Total, consumed, extra):
    remaining_data = (Total - consumed) + extra
    total_available_data = Total + extra
    return remaining_data, total_available_data

Total = 50
consumed = 18
extra = 5
print(Mobile_Data_Usage_Calculator(Total, consumed, extra))

#9
def Bill_Calculator(Product_price, Quantity, Discount, Delivery_charge):
    total_price = Product_price * Quantity
    discount_amount = (total_price * Discount) / 100
    final_bill = total_price - discount_amount + Delivery_charge
    return total_price, discount_amount, final_bill

Product_price = 2500
Quantity = 3
Discount = 10
Delivery_charge = 100
print(Bill_Calculator(Product_price, Quantity, Discount, Delivery_charge))

#10
def Bank_Account_Balance_Calculator(bank_balance, Deposited_amount, Withdrawn_amount, Bank_maintenance_fee):
    total_deposite = bank_balance + Deposited_amount
    total_withdrawn = Withdrawn_amount + Bank_maintenance_fee
    final_bank_balance = total_deposite - total_withdrawn
    return total_deposite, total_withdrawn, final_bank_balance

bank_balance = 20000
Deposited_amount = 5000
Withdrawn_amount = 3000
Bank_maintenance_fee = 150
print(Bank_Account_Balance_Calculator(
    bank_balance, Deposited_amount, Withdrawn_amount, Bank_maintenance_fee
))
