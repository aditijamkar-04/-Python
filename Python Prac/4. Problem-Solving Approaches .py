# 3. Problem-Solving Approaches : Level 3 – Advanced

"""

QUESTION:1
Electricity Consumption Analyzer ⚡
A household records electricity consumption for six months:
- January = 120 units
- February = 150 units
- March = 180 units
- April = 140 units
- May = 200 units
- June = 160 units
Write a function that accepts all six monthly values and returns:
1. Total electricity consumption.
2. Average monthly consumption.
3. Highest monthly consumption.
4. Lowest monthly consumption.


QUESTION:2
Digital Wallet Transaction Calculator 💳
A customer has a digital wallet.
- Initial balance = ₹10,000
- Transaction 1 (credit) = ₹2,500
- Transaction 2 (debit) = ₹1,200
- Transaction 3 (credit) = ₹3,000
- Transaction 4 (debit) = ₹800
Write a function that accepts all five values and returns:
1. Total credited amount.
2. Total debited amount.
3. Final wallet balance.
4. Net transaction amount.

QUESTION:3
Vehicle Mileage and Fuel Cost Analyzer 🚘
A car travels different distances during three trips.
- Trip 1 distance = 120 km
- Trip 2 distance = 180 km
- Trip 3 distance = 150 km
- Total fuel consumed = 30 litres
- Petrol price = ₹105 per litre
Write a function that accepts all five values and returns:
1. Total distance travelled.
2. Average distance per trip.
3. Mileage of the car (km per litre).
4. Total petrol expense.

QUESTION:4
Student Examination Result Analyzer 📚
A student receives marks in five subjects:
- Mathematics = 85
- Python = 92
- SQL = 78
- Statistics = 88
- English = 75
Write a function that accepts all five subject marks and returns:
1. Total marks.
2. Average marks.
3. Highest marks.
4. Lowest marks.
5. Percentage.

QUESTION:5
Monthly Household Budget Analyzer 🏠
A family has a monthly income and the following expenses:
- Monthly income = ₹50,000
- Rent = ₹12,000
- Food = ₹8,000
- Electricity = ₹2,000
- Transportation = ₹3,000
- Other expenses = ₹5,000
Write a function that accepts all six values and returns:
1. Total monthly expenses.
2. Remaining balance.
3. Average expense across the five categories.
4. Percentage of income spent.

QUESTION:6
Employee Salary Analyzer

An employee has the following salary details:
- Basic Salary = ₹30,000
- HRA = ₹8,000
- DA = ₹5,000
- Bonus = ₹4,000
- Tax = ₹3,000
Write a function that accepts all five values and returns:
1. Gross Salary (Basic + HRA + DA + Bonus).
2. Net Salary (Gross Salary − Tax).
3. Total allowances (HRA + DA).
4. Bonus percentage of Gross Salary.

QUESTION:7
Online Shopping Order Analyzer
A customer purchases:
- Laptop = ₹55,000
- Mouse = ₹800
- Keyboard = ₹1,200
- Headphones = ₹2,000
Discount = 10% on the total product cost.
Delivery charge = ₹200.
Write a function that accepts all four product prices and returns:
1. Total product cost.
2. Discount amount.
3. Final amount after discount.
4. Final bill including delivery charge.

"""

#1
def py(January, February, March, April, May, June):
    total = January + February + March + April + May + June
    avg = total / 6
    highest = max(January, February, March, April, May, June)
    lowest = min(January, February, March, April, May, June)
    return total, avg, highest, lowest
January = 120
February = 150
March = 180
April = 140
May = 200
June = 160
print(py(January, February, March, April, May, June))

#2
def py(initial, t1c, t2d, t3c, t4d):
    total_credit = t1c + t3c
    total_debit = t2d + t4d
    final = initial + total_credit - total_debit
    net = total_credit - total_debit
    return total_credit, total_debit, final, net
initial = 10000
t1c = 2500
t2d = 1200
t3c = 3000
t4d = 800
print(py(initial, t1c, t2d, t3c, t4d))

#3
def py(t1, t2, t3, total_fuel, petrol_price):
    total_dist = t1 + t2 + t3
    avg_dist = total_dist / 3
    mileage = total_dist / total_fuel
    total_expense = total_fuel * petrol_price
    return total_dist, avg_dist, mileage, total_expense
t1 = 120
t2 = 180
t3 = 150
total_fuel = 30
petrol_price = 105
print(py(t1, t2, t3, total_fuel, petrol_price))

#4
def py(M, P, S, St, E):
    total = M + P + S + St + E
    avg = total / 5
    highest = max(M, P, S, St, E)
    lowest = min(M, P, S, St, E)
    percentage = (total / 500) * 100
    return total, avg, highest, lowest, percentage
M = 85
P = 92
S = 78
St = 88
E = 75
print(py(M, P, S, St, E))

#5
def py(income, rent, food, electricity, trans, other):
    total = rent + food + electricity + trans + other
    remaining = income - total
    avg = total / 5
    percentage = (total / income) * 100
    return total, remaining, avg, percentage
income = 50000
rent = 12000
food = 8000
electricity = 2000
trans = 3000
other = 5000
print(py(income, rent, food, electricity, trans, other))

#6
def py(salary, HRA, DA, bonus, tax):
    Gross = salary + HRA + DA + bonus
    Net = Gross - tax
    Total = HRA + DA
    percentage = (bonus / Gross) * 100
    return Gross, Net, Total, percentage
salary = 30000
HRA = 8000
DA = 5000
bonus = 4000
tax = 3000
print(py(salary, HRA, DA, bonus, tax))

#7
def py(L, M, K, H, Delivery, Discount):
    total = L + M + K + H
    Discount_amount = (total * Discount) / 100
    final = total - Discount_amount
    final_bill = final + Delivery
    return total, Discount_amount, final, final_bill
L = 55000
M = 800
K = 1200
H = 2000
Discount = 10
Delivery = 200
print(py(L, M, K, H, Delivery, Discount))
