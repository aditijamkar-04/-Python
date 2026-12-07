"""
Question 1:
Number Analysis 🔢
Write a Python function that accepts one integer and returns:
1. The square of the number.
2. The cube of the number.
3. The last digit of the number.
Display all three returned values.

Question 2:
Number Digit Calculator 🔢
Write a Python function that accepts a two-digit integer and returns:
1. The first digit.
2. The second digit.
3. The sum of both digits.

Question 3:
Time Converter ⏰
Write a Python function that accepts total seconds and returns:
1. Total minutes.
2. Remaining seconds.

Question 4:
Number Reversal 🔄
Write a Python function that accepts a three-digit integer and returns its reversed number.

Question 5:
Three-Digit Number Calculator 🔢
Write a Python function that accepts a three-digit integer and returns:
1. Sum of its digits.
2. Product of its digits.
3. Difference between the first and last digits.

Question 6:
Shopping Bill Splitter 🛍️
A group of friends purchases products from a shop.
- Product A price = ₹450
- Product B price = ₹350
- Product C price = ₹200
- Discount = 10%
- Number of friends = 4
Write a function that accepts all five values and returns:
1. Total shopping amount.
2. Discount amount.
3. Final amount after discount.
4. Amount payable by each friend.

Question 7:
Age Calculator 🎂
Write a Python function that accepts:
- Current year
- Birth year
The function must return:
1. Person's age.
2. Approximate age after 5 years.
3. Approximate birth year after 10 years from the current year.

Question 8:
Restaurant Bill Calculator 🍽️
A group of friends visits a restaurant.
- Food bill = ₹2,400
- GST = 5%
- Service charge = 10%
- Number of friends = 4
Write a function that accepts all four values and returns:
1. GST amount.
2. Service charge amount.
3. Total bill including GST and service charge.
4. Amount payable by each friend.

Question 9:
Employee Working Hours Calculator 🧑‍💻
An employee works for different hours during a week.
- Monday = 8 hours
- Tuesday = 7 hours
- Wednesday = 9 hours
- Thursday = 8 hours
- Friday = 6 hours
Write a function that accepts all five values and returns:
1. Total working hours.
2. Average working hours per day.
3. Remaining hours to reach a 40-hour weekly target.

"""

#1
def py(n):
    square = n ** 2
    cube = n ** 3
    last_digit = n % 10
    return square, cube, last_digit
n = 5
print(py(n))

#2
def py(n):
    first_digit = n // 10
    second_digit = n % 10
    digit_sum = first_digit + second_digit
    return first_digit, second_digit, digit_sum
n = 47
print(py(n))

#3
def py(n):
    total = n // 60
    remaining = n % 60
    return total, remaining
n = 150
print(py(n))

#4
def py(n):
    first_digit = n // 100
    second_digit = (n // 10) % 10
    third_digit = n % 10
    reverse = (third_digit * 100) + (second_digit * 10) + first_digit
    return reverse
n = 123
print(py(n))

#5
def py(n):
    first_digit = n // 100
    second_digit = (n // 10) % 10
    third_digit = n % 10
    total = first_digit + second_digit + third_digit
    product = first_digit * second_digit * third_digit
    diff = first_digit - third_digit
    return total, product, diff
n = 352
print(py(n))

#6
def py(A, B, C, Discount, n):
    total = A + B + C
    Discount_amount = (total * Discount) / 100
    final = total - Discount_amount
    each_frd = final / n
    return total, Discount_amount, final, each_frd
A = 450
B = 350
C = 200
Discount = 10
n = 4
print(py(A, B, C, Discount, n))

#7
def py(current, birth):
    age = current - birth
    approx_age = age + 5
    approx_birth_year_after_10yr = current + 10
    return age, approx_age, approx_birth_year_after_10yr
current = 2026
birth = 2004
print(py(current, birth))

#8
def py(food, gst, sc, n):
    gst_amount = (food * gst) / 100
    sc_amount = (food * sc) / 100
    total = food + gst_amount + sc_amount
    each_friend = total / n
    return gst_amount, sc_amount, total, each_friend
food = 2400
gst = 5
sc = 10
n = 4
print(py(food, gst, sc, n))

#9
def py(mon, tue, wed, thu, fri):
    total = mon + tue + wed + thu + fri
    avg = total / 5
    remaining = 40 - total
    return total, avg, remaining
mon = 8
tue = 7
wed = 9
thu = 8
fri = 6
print(py(mon, tue, wed, thu, fri))


