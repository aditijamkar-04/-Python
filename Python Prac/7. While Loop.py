""""
Q1: Armstrong Number Checker
Create a function def py(n) using a while loop.

Requirements:
- Check whether the given number is an Armstrong number.
- Do not convert the number into a string.
- Do not use built-in functions for digit counting.
- Return "Armstrong" or "Not Armstrong".

Q2 – Perfect Number Checker
Create a function def py(n) using a while loop.
Requirements:
- Check whether a number is a Perfect Number.
- A perfect number is equal to the sum of its positive divisors, excluding itself.
- Return "Perfect Number" or "Not Perfect Number".
- Do not use built-in functions to calculate the divisors' sum.

Q3 – Strong Number Checker
Create a function def py(n) using a while loop.
Requirements:
- Check whether the given number is a Strong Number.
- A Strong Number is equal to the sum of the factorials of its digits.
- Do not convert the number into a string.
- Do not use math.factorial().
- Return "Strong Number" or "Not Strong Number".

Q4 – Fibonacci Series
Create a function def py(n) using a while loop.
Requirements:
- Print the first n terms of the Fibonacci series.
- Start the series with 0 and 1.
- Use a while loop.
- Do not use recursion.

Q5 – Number Guessing Attempts
Create a function def py(secret, attempts) using a while loop.
Requirements:
- The secret number is 7.
- The user has a limited number of attempts.
- If the guessed number equals the secret number, return "Correct Guess".
- If all attempts are used without guessing correctly, return "Game Over".
- Use a while loop.
- For this question, take guesses from a predefined list instead of using input().

Q6 – ATM PIN Verification
Create a function def py(correct_pin, entered_pins, attempts) using a while loop.
Requirements:
- Correct PIN is 1234.
- User gets 3 attempts.
- If entered PIN matches, return "Access Granted".
- If all attempts are used, return "Card Blocked".
- Use a predefined list instead of input().

Q7 – Prime Number Checker
Create a function def py(n) using a while loop.
Requirements:
- Check whether the given number is prime.
- A prime number has exactly two factors: 1 and itself.
- Return "Prime Number" or "Not Prime Number".
- Do not use for loop.
- Do not use any external library.
"""

#1
def py(n):
  original=n
  sum=0
  while n>0:
    digit=n%10
    sum+=digit**3
    n//=10
  if sum== original:
      return "Armstrong"
  else:
      return "Not Armstrong"
n = 153
print(py(n))

#2
def py(n):
  original=n
  i=1
  sum=0
  while i<n:
    if n%i==0:
      sum+=i
    i+=1
  if sum==original:
    return "Perfect Number" 
 else:
    return "Not Perfect Number"
n = 28
print(py(n))  

#3
def py(n):
  original=n
  sum=0
  while n>0:
    digit=n%10
    fact=1
    i=1
    if i<n:
      fact*=i
      i+=1
    sum+=fact
    n//=10
  if sum==original:
    return "Strong Number" 
 else:
    return "Not Strong Number"
n = 145
print(py(n)) 

#4
def py(n):
    a = 0
    b = 1
    count = 0
    while count < n:
        print(a)
        next_num = a + b
        a = b
        b = next_num
        count += 1
n = 7
py(n)

#5
def py(secret, guesses, attempts):
    i = 0
    while attempts > 0 and i < len(guesses):
        if guesses[i] == secret:
            return "Correct Guess"
        attempts -= 1
        i += 1
    return "Game Over"
secret = 7
guesses = [3, 5, 7]
attempts = 3
print(py(secret, guesses, attempts))

#6
def py(correct_pin, entered_pins, attempts):
   i = 0
    while attempts > 0 and i < len(entered_pins):
        if entered_pins[i] == correct_pin:
            return "Access Granted"
        attempts -= 1
        i += 1
    return "Card Blocked"
correct_pin = 1234
entered_pins = [1111, 2222, 1234]
attempts = 3
py(correct_pin, entered_pins, attempts)

#7
def py(n):
    if n <= 1:
        return "Not Prime Number"
    i = 2
    while i < n:
        if n % i == 0:
            return "Not Prime Number"
        i += 1
    return "Prime Number"
n = 17
print(py(n))
