
# Python Functions
# 2. Function Execution, Print and Return


# 1. Passing Values between Multiple Functions

def main_function(x, y):
    print(x, y)
    calculate_product(x * y)
    print("hello")
    display_even_values(x + y)


def calculate_product(p):
    i = 1

    while i <= p:
        print(p + 1)
        i += 1


def display_even_values(q):
    for i in range(0, q, 2):
        print(i * 2)


main_function(3, 4)


# 2. Calling Multiple Functions with Loops

def main_function(a, b):
    display_message(5, 0)
    display_values(7, 8)
    print("bye")


def display_message(a, b):
    i = 1

    while i <= (a + b):
        if i % 2 == 0:
            print("hello")
        else:
            print("bye")

        i *= 2


def display_values(x, y):
    s = x - y + 1

    for i in range(s):
        print("hello")
        print(i + 2)
        print("bye")


main_function(2, 3)


# 3. Function Using Print Statement

def calculate_product(x, y):
    print(x * y)


def display_result():
    print(calculate_product(4, 5))


display_result()


# 4. Function Using Return Statement

def calculate_product(x, y):
    return x * y


def display_result():
    print(calculate_product(4, 5))


display_result()


# 5. Difference between Print and Return in Nested Functions

def calculate_result(a, b):
    print(calculate_values(a, b))
    print(a * b)


def calculate_values(x, y):
    print(x + y)


calculate_result(3, 4)


# 6. Returning a Value from a Nested Function

def calculate_result(a, b):
    print(calculate_values(a, b))
    print(a * b)


def calculate_values(x, y):
    return x + y


calculate_result(2, 3)


# 7. Return Statement Stops Function Execution

def calculate_sum(a, b):
    return a + b

    # This statement will not execute.
    # calculate_product(a, b)


def calculate_product(x, y):
    print(x * y)


result = calculate_sum(4, 5)
print(result)


# 8. Calling Multiple Functions and Returning a Value

def main_function(a, b):
    print("hello")

    display_value(a, b)

    print(a + b)

    result = increment_value(a + b)

    return result


def display_value(x, y):
    print(x)


def increment_value(p):
    return p + 1


result = main_function(7, 8)
print("Returned value:", result)


# 9. Function Calling and Ignoring Return Values

def main_function(a):
    calculate_value(a)

    print(a + 1)

    display_value(a * 2)

    display_message(a + 5)

    result = square_number(a ** 2)

    return result


def calculate_value(x):
    return x + 9


def display_value(p):
    print(p + 2)


def display_message(x):
    return "hello"


def square_number(m):
    return m ** 2


result = main_function(2)
print("Returned value:", result)


# 10. Printing the Return Value of a Function

def main_function(a):
    calculate_value(a)

    print(a + 1)

    print(display_value(a * 2))

    print(display_message(a + 5))

    result = square_number(a ** 2)

    return result


def calculate_value(x):
    return x + 9


def display_value(p):
    print(p + 2)


def display_message(x):
    return "hello"


def square_number(m):
    return m ** 2


result = main_function(2)
print("Returned value:", result)


# 11. Storing the Result of a Function Call

def calculate_sum(a, b):
    print(a + b)


result = calculate_sum(3, 4)

print("Stored value:", result)


# 12. Nested Function Call with Print

def main_function(x, y):
    print(calculate_product(x, y))


def calculate_product(a, b):
    print(a * b)


main_function(2, 3)
