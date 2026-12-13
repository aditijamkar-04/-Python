
# Python Functions
# Level 1 - Basic Function Practice


# Q1. Add Two Numbers

def add_numbers(a, b):
    return a + b


result = add_numbers(10, 20)
print("Addition:", result)


# Q2. Find Square of a Number

def calculate_square(n):
    return n ** 2


result = calculate_square(20)
print("Square:", result)


# Q3. Find Area of a Rectangle

def calculate_rectangle_area(length, width):
    return length * width


result = calculate_rectangle_area(10, 20)
print("Rectangle Area:", result)


# Q4. Convert Celsius to Fahrenheit

def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


result = celsius_to_fahrenheit(37)
print("Temperature in Fahrenheit:", result)


# Q5. Find Average of Three Numbers

def calculate_average(a, b, c):
    return (a + b + c) / 3


result = calculate_average(10, 20, 30)
print("Average:", result)


# Q6. Calculate Simple Interest

def calculate_simple_interest(principal, rate, time):
    return (principal * rate * time) / 100


result = calculate_simple_interest(5000, 4, 2)
print("Simple Interest:", result)


# Q7. Calculate Power of a Number

def calculate_power(base, exponent):
    return base ** exponent


result = calculate_power(9, 2)
print("Power:", result)


# Q8. Calculate Perimeter of a Rectangle

def calculate_rectangle_perimeter(length, width):
    return 2 * (length + width)


result = calculate_rectangle_perimeter(10, 20)
print("Rectangle Perimeter:", result)


# Q9. Calculate Area of a Circle

def calculate_circle_area(radius):
    return 3.14 * radius ** 2


result = calculate_circle_area(5)
print("Circle Area:", result)


# Q10. Return First and Last Character of a String

def get_first_and_last_character(text):
    return text[0], text[-1]


text = "hdgqwkhvk"

result = get_first_and_last_character(text)
print("First and Last Characters:", result)


# Q11. Reverse a String

def reverse_string(text):
    return text[::-1]


result = reverse_string("python")
print("Reversed String:", result)


# Q12. Find Length of a String

def find_string_length(text):
    return len(text)


result = find_string_length("python")
print("String Length:", result)


# Q13. Convert String to Uppercase

def convert_to_uppercase(text):
    return text.upper()


result = convert_to_uppercase("python")
print("Uppercase String:", result)


# Q14. Find Remainder of Two Numbers

def find_remainder(a, b):
    return a % b


result = find_remainder(10, 3)
print("Remainder:", result)


# Q15. Remove Spaces from a String

def remove_spaces(text):
    return text.replace(" ", "")


result = remove_spaces("Python Programming")
print("String without Spaces:", result)
