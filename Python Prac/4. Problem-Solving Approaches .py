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
QUESTION:4
QUESTION:5
QUESTION:6
QUESTION:7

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
