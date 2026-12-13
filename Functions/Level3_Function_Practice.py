
# Python Functions
# Level 3 - Loop-Based Function Practice


# Q1. Print Numbers from 1 to N (Using For Loop)

def print_numbers_for(n):
    for i in range(1, n + 1):
        print(i)


print_numbers_for(10)


# Q2. Print Numbers from 1 to N (Using While Loop)

def print_numbers_while(n):
    i = 1

    while i <= n:
        print(i)
        i += 1


print_numbers_while(10)


# Q3. Find Sum from 1 to N (Using While Loop)

def calculate_sum_while(n):
    total = 0
    i = 1

    while i <= n:
        total += i
        i += 1

    return total


result = calculate_sum_while(5)
print("Sum:", result)


# Q4. Find Sum from 1 to N (Using For Loop)

def calculate_sum_for(n):
    total = 0

    for i in range(1, n + 1):
        total += i

    return total


result = calculate_sum_for(20)
print("Sum:", result)


# Q5. Find Factorial (Using While Loop)

def calculate_factorial_while(n):
    if n < 0:
        return "Factorial is not defined for negative numbers"

    fact = 1
    i = 1

    while i <= n:
        fact *= i
        i += 1

    return fact


result = calculate_factorial_while(4)
print("Factorial:", result)


# Q6. Find Factorial (Using For Loop)

def calculate_factorial_for(n):
    if n < 0:
        return "Factorial is not defined for negative numbers"

    fact = 1

    for i in range(1, n + 1):
        fact *= i

    return fact


result = calculate_factorial_for(4)
print("Factorial:", result)


# Q7. Print Multiplication Table (Using For Loop)

def print_table_for(n):
    for i in range(1, 11):
        print(n * i)


print_table_for(10)


# Q8. Print Multiplication Table (Using While Loop)

def print_table_while(n):
    i = 1

    while i <= 10:
        print(n * i)
        i += 1


print_table_while(10)


# Q9. Count Digits of a Number (Using While Loop)

def count_digits_while(n):
    n = abs(n)

    if n == 0:
        return 1

    count = 0

    while n > 0:
        n //= 10
        count += 1

    return count


result = count_digits_while(1650)
print("Digit Count:", result)


# Q10. Count Digits of a Number (Using String)

def count_digits_string(n):
    return len(str(abs(n)))


result = count_digits_string(10676757)
print("Digit Count:", result)


# Q11. Find Sum of Digits (Using While Loop)

def calculate_digit_sum_while(n):
    n = abs(n)
    total = 0

    while n > 0:
        digit = n % 10
        total += digit
        n //= 10

    return total


result = calculate_digit_sum_while(33333)
print("Sum of Digits:", result)


# Q12. Find Sum of Digits (Using String)

def calculate_digit_sum_string(n):
    total = 0

    for digit in str(abs(n)):
        total += int(digit)

    return total


result = calculate_digit_sum_string(5647)
print("Sum of Digits:", result)


# Q13. Reverse a Number (Using While Loop)

def reverse_number_while(n):
    sign = -1 if n < 0 else 1
    n = abs(n)
    reverse = 0

    while n > 0:
        digit = n % 10
        reverse = reverse * 10 + digit
        n //= 10

    return sign * reverse


result = reverse_number_while(13435)
print("Reversed Number:", result)


# Q14. Reverse a Number (Using String)

def reverse_number_string(n):
    sign = -1 if n < 0 else 1
    reverse = str(abs(n))[::-1]

    return sign * int(reverse)


result = reverse_number_string(4323547)
print("Reversed Number:", result)


# Q15. Count Vowels in a String (Using For Loop)

def count_vowels_for(text):
    vowels = 0

    for character in text.lower():
        if character in "aeiou":
            vowels += 1

    return vowels


result = count_vowels_for("kjedhfgkaegwf")
print("Vowel Count:", result)


# Q16. Count Vowels in a String (Using While Loop)

def count_vowels_while(text):
    i = 0
    vowels = 0
    text = text.lower()

    while i < len(text):
        if text[i] in "aeiou":
            vowels += 1

        i += 1

    return vowels


result = count_vowels_while("saaaagsfyfdjsaa")
print("Vowel Count:", result)


# Q17. Find Largest and Second Largest Digits (Using While Loop)

def find_largest_two_digits_while(n):
    n = abs(n)

    largest = -1
    second_largest = -1

    while n > 0:
        digit = n % 10

        if digit > largest:
            second_largest = largest
            largest = digit

        elif digit > second_largest and digit != largest:
            second_largest = digit

        n //= 10

    if largest == -1:
        return "No digits found"
    elif second_largest == -1:
        return largest, "No distinct second largest digit"

    return largest, second_largest


result = find_largest_two_digits_while(12355628)
print("Largest and Second Largest:", result)


# Q18. Find Largest and Second Largest Digits (Using For Loop)

def find_largest_two_digits_for(n):
    largest = -1
    second_largest = -1

    for character in str(abs(n)):
        digit = int(character)

        if digit > largest:
            second_largest = largest
            largest = digit

        elif digit > second_largest and digit != largest:
            second_largest = digit

    if largest == -1:
        return "No digits found"
    elif second_largest == -1:
        return largest, "No distinct second largest digit"

    return largest, second_largest


result = find_largest_two_digits_for(83469)
print("Largest and Second Largest:", result)


# Q19. Check Whether a Number is Prime

def check_prime(n):
    if n <= 1:
        return "Not Prime"

    divisor_count = 0

    for i in range(1, n + 1):
        if n % i == 0:
            divisor_count += 1

    if divisor_count == 2:
        return "Prime"
    else:
        return "Not Prime"


result = check_prime(7)
print("Prime Status:", result)


# Q20. Check Another Prime Number Example

result = check_prime(10)
print("Prime Status:", result)
