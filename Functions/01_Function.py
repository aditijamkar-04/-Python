
# Python Functions
# 1. Function without Parameters


def greet():
    print("kaise ho?")


greet()


# 2. Function with Two Parameters


def add_numbers(a, b):
    print(a + b)


add_numbers(2, 3)


# 3. Calling One Function Inside Another Function


def calculate_sum(a, b):
    print(a + b)
    display_message()


def display_message():
    print("hi")


calculate_sum(5, 6)


# 4. Passing Arguments to Another Function


def calculate_expression(a, b):
    print(a + b * 2)
    calculate_power(5, 6)


def calculate_power(x, y):
    print(x ** y)


calculate_expression(2, 3)


# 5. Using Local Variables inside a Function


def calculate_difference(a, b):
    x = 5
    y = 6

    print(a - b)
    multiply_numbers(x, y)


def multiply_numbers(x, y):
    print(x * y)


calculate_difference(4, 5)


# 6. Calling Multiple Functions


def calculate_difference_and_multiply(a, b):
    x = 5
    y = 6

    print(a - b)
    multiply_and_display(x, y)


def multiply_and_display(x, y):
    print(x * y)
    display_text()


def display_text():
    print("just tell")


calculate_difference_and_multiply(4, 5)


# 7. Calling the Same Function Multiple Times


def calculate_result(a, b):
    display_hello()
    print(a + b + 2)
    display_hello()


def display_hello():
    print("hello")


calculate_result(4, 5)


# 8. Passing Values between Multiple Functions


def main_function():
    a = b = 6

    calculate_subtraction(a, b)
    print("hello")
    display_nothing(4, 8)


def calculate_subtraction(x, y):
    print(x - y)


def display_nothing(p, q):
    print("nothing")


main_function()


# 9. Function Calling without Required Arguments
# This is an incorrect function call.
# Uncomment the following code separately to observe TypeError.


# def add_values(a, b):
#     print(a + b)
#
#
# add_values()
# TypeError: Missing 2 required positional arguments.


# Correct function calls:

def add_values(a, b):
    print(a + b)


add_values(2, 3)
