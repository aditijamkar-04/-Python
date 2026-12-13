
# Python Functions
# Level 2 - Conditional Function Practice


# Q1. Check Whether a Number is Positive, Negative or Zero

def check_positive_or_negative(n):
    if n > 0:
        return "Positive"
    elif n < 0:
        return "Negative"
    else:
        return "Zero"


result = check_positive_or_negative(10)
print("Number:", result)


# Q2. Check Whether a Number is Even or Odd

def check_even_or_odd(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"


result = check_even_or_odd(10)
print("Number:", result)


# Q3. Find the Greater of Two Numbers

def find_greater_number(a, b):
    if a > b:
        return a
    elif b > a:
        return b
    else:
        return "Both numbers are equal"


result = find_greater_number(10, 50)
print("Greater Number:", result)


# Q4. Check Voting Eligibility

def check_voting_eligibility(age):
    if age < 0:
        return "Invalid age"
    elif age < 18:
        return "Not Eligible"
    else:
        return "Eligible"


result = check_voting_eligibility(20)
print("Voting Status:", result)


# Q5. Check Whether a Number is Divisible by 5

def check_divisibility_by_5(n):
    if n % 5 == 0:
        return "Divisible by 5"
    else:
        return "Not Divisible by 5"


result = check_divisibility_by_5(3)
print("Divisibility:", result)


# Q6. Check Leap Year

def check_leap_year(year):
    if year % 400 == 0:
        return "Leap Year"
    elif year % 100 == 0:
        return "Not a Leap Year"
    elif year % 4 == 0:
        return "Leap Year"
    else:
        return "Not a Leap Year"


result = check_leap_year(2024)
print("Year Status:", result)


# Q7. Find the Largest of Three Numbers

def find_largest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c


result = find_largest_of_three(10, 30, 9)
print("Largest Number:", result)


# Q8. Check Whether a Character is a Vowel or Consonant

def check_vowel_or_consonant(character):
    if len(character) != 1 or not character.isalpha():
        return "Enter a single alphabet"
    elif character.lower() in "aeiou":
        return "Vowel"
    else:
        return "Consonant"


result = check_vowel_or_consonant("d")
print("Character Type:", result)


# Q9. Check Whether a String is a Palindrome

def check_palindrome(text):
    if text == text[::-1]:
        return True
    else:
        return False


result = check_palindrome("dfsgdaf")
print("Is Palindrome:", result)


# Q10. Check Another Palindrome Example

result = check_palindrome("madam")
print("Is Palindrome:", result)


# Q11. Check Armstrong Number Without Loops (Three-Digit Number)

def check_armstrong_number(n):
    if n < 100 or n > 999:
        return "Enter a three-digit positive number"

    first_digit = n // 100
    second_digit = (n // 10) % 10
    third_digit = n % 10

    total = (
        first_digit ** 3
        + second_digit ** 3
        + third_digit ** 3
    )

    if total == n:
        return "Armstrong Number"
    else:
        return "Not an Armstrong Number"


result = check_armstrong_number(153)
print("Armstrong Status:", result)


# Q12. Check Whether a Number is Divisible by Both 3 and 5

def check_divisibility_by_3_and_5(n):
    if n % 3 == 0 and n % 5 == 0:
        return "Divisible by both 3 and 5"
    else:
        return "Not Divisible by both 3 and 5"


result = check_divisibility_by_3_and_5(15)
print("Divisibility:", result)


# Q13. Electricity Bill Calculator

def calculate_electricity_bill(units):
    if units < 0:
        return "Invalid units"
    elif units <= 100:
        return units * 5
    elif units <= 200:
        return (100 * 5) + (units - 100) * 7
    else:
        return (100 * 5) + (100 * 7) + (units - 200) * 10


result = calculate_electricity_bill(250)
print("Electricity Bill:", result)


# Q14. Login Validation

def validate_login(username, password):
    if username == "admin" and password == "1234":
        return "Login Successful"
    else:
        return "Invalid Login"


result = validate_login("admin", "1234")
print("Login Status:", result)
