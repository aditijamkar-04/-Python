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

"""

# 1
def customer_purchase(product_price, quality_purchase):
    total_bill = product_price * quality_purchase
    return total_bill

product_price = 50
quality_purchase = 4
print(customer_purchase(product_price, quality_purchase))

# 2
def shopping_discount(price, discount):
    discount_amount = (price * discount) / 100
    final_price = price - discount_amount
    return final_price
price = 1000
discount = 10
print(shopping_discount(price, discount))

# 3
