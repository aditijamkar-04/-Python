# Python while Loop:
# Syntax: 
  while condition:
    statement

# EX: 
i = 1
while i <= 5:
    print(i)
    i += 1
# ==============================
"""

Question 1
Create a function using def py() that prints numbers from 1 to 10 using a while loop.
Requirements:
- Use while.
- Use a counter variable.
- Print numbers from 1 to 10.
- Do not use a for loop.

Question 2 – Sum of Natural Numbers
Create a function def py(n) using a while loop.
Requirements:
- Calculate the sum of numbers from 1 to n.
- Return the final sum.
- Do not use sum().

Question 3 – Reverse a Number
Create a function def py(n) using a while loop.
Requirements:
- Reverse the given number.
- Return the reversed number.
- Do not convert the number into a string.

Question 4 – Count Digits
Create a function def py(n) using a while loop.
Requirements:
- Count the total number of digits.
- Return the digit count.
- Do not convert the number into a string.

Question 5: Palindrome Number
Create a function def py(n) using a while loop.
Requirements:
- Reverse the given number.
- Check whether the original number and reversed number are equal.
- If equal, return "Palindrome".
- Otherwise, return "Not Palindrome".
- Do not convert the number into a string.

Question 6: Even and Odd Digit Counter
Create a function def py(n) using a while loop.
Requirements:
- Count how many even digits are present.
- Count how many odd digits are present.
- Return both counts.
- Do not convert the number into a string.

Question 7: Find Largest Digit
Create a function def py(n) using a while loop.
Requirements:
- Find the largest digit in the given number.
- Return the largest digit.
- Do not convert the number into a string.
- Do not use max().

Question 8: Find Smallest Digit
Create a function def py(n) using a while loop.
Requirements:
- Find the smallest digit in the given number.
- Return the smallest digit.
- Do not convert the number into a string.
- Do not use min().

Question 9: Calculate Product of Digits
Create a function def py(n) using a while loop.
Requirements:
- Calculate the product of all digits.
- Return the final product.
- Do not convert the number into a string.
- Do not use math.prod().
"""
# ==============================

#1
def py():
  i=1
  while i<=10:
    print(i)
    i+=1
py()

#2
def py(n):
  i=1
  sum=0
  while i<=n:
    sum+=i
    i+=1
  return sum
n=10
print(py(n))

#3
def py(n):
    rev = 0
    while n > 0:
        digit = n % 10
        rev = (rev * 10) + digit
        n = n // 10
    return rev
n = 12345
print(py(n))

#4
def py(n):
  count=0
  while n>0:
    digit =n%10
    count+=1
    n//=10
  return count

n = 987654
print(py(n))

#5
def py(n):
  rev=0
  original=n
  while n>0:
    digit=n%10
    rev=(rev*10)+digit
    n//=10
  if rev==original:
    return "Palindrome"
  else:
    return "Not Palindrome"
n=121
print(py(n))

#6
def py(n):
   even=0
   odd=0
   while n>0:
     digit=n%10
     if digit%2==0:
       even+=1
     else:
       odd+=1
     n//=10
   return even,odd
n = 1234567
print(py(n))

#7
def py(n):
  max_digit=0
  while n>0:
    digit=n%10
    if digit > max_digit:
      max_digit = digit
    n//=10
  return max_digit
n = 583927
print(py(n))

#8
def py(n):
  min_digit=n
  while n>0:
    digit=n%10
    if digit < min_digit:
      min_digit = digit
    n//=10
  return min_digit
n = 583927
print(py(n))

#9
def py(n):
  prod=1
  while n>0:
    digit=n%10
    prod*=digit
    n//=10
  return prod
n = 2345
print(py(n))
