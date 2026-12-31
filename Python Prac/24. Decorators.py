"""
Decorators:
A decorator is a function that modifies or extends the behaviour of another function without changing its original code.
EX:
def decorator(func):
    def wrapper(name):
        print("Welcome!")
        func(name)
    return wrapper
@decorator
def py(name):
    print("Hello", name)
py("Anisha")

EX:
def decorator(func):
    def wrapper(*args, **kwargs):
        print("Function started")
        result = func(*args, **kwargs)
        print("Function completed")
        return result
    return wrapper
@decorator
def py(a, b):
    return a + b
print(py(10, 20))

Questions:
Level 1 – Basic (4 Questions)
Q1.
Create a decorator that prints "Before execution" before calling the original function.
Q2.
Create a decorator that prints "Welcome to Python" after executing the original function.
Q3.
Create a decorator that prints "Function Started" before and "Function Ended" after executing a function.
Q4.
Create a decorator that takes a function as an argument and prints "Decorated Function" before calling it.
Level 2 – Intermediate (5 Questions)
Q5.
Create a decorator that accepts a function with one argument (name) and prints "Hello" before calling the function.
Q6.
Create a decorator that accepts two arguments and returns their addition.
Q7.
Create a decorator that converts the returned string of a function into uppercase.
Q8.
Create a decorator that prints "Login Successful" before executing a function that displays "Welcome User".
Q9.
Create a decorator using *args and **kwargs that can work with functions having different numbers of arguments.
Level 3 – Advanced (6 Questions)
Q10.
Create a decorator that calculates and displays the execution time of a function using the time module.
Q11.
Create a decorator that checks whether a number is positive before executing the original function. If the number is negative, display "Negative number not allowed".
Q12.
Create a decorator that executes a function only if the user is an admin.
Q13.
Create a decorator that counts how many times a function has been called.
Q14.
Create a decorator that checks whether a function's returned number is even or odd.
Q15.
Create two decorators:
- First decorator prints "Good Morning".
- Second decorator prints "Welcome to Python".

"""

#1
def decorator(func):
    def wrapper():
        print("Before execution")
        func()
    return wrapper
@decorator
def py():
    print("Hello Python")
py()

#2
def decorator(func):
    def wrapper():
        func()
        print("Welcome to Python")
    return wrapper
@decorator
def py():
    print("Hello")
py()

#3
def decorator(func):
    def wrapper():
        print("Function Started")
        func()
        print("Function Ended")
    return wrapper
@decorator
def py():
    print("Executing function")
py()

#4
def decorator(func):
    def wrapper():
        print("Decorated Function")
        func()
    return wrapper
@decorator
def py():
    print("Original Function")
py()

#5
def decorator(func):
    def wrapper(name):
        print("Hello")
        func(name)
    return wrapper
@decorator
def py(name):
    print(name)
py("Ash")

#6
def decorator(func):
    def wrapper(a, b):
        return func(a, b)
    return wrapper
@decorator
def py(a, b):
    return a + b
print(py(10, 20))

#7
def decorator(func):
    def wrapper():
        result = func()
        return result.upper()
    return wrapper
@decorator
def py():
    return "hello python"
print(py())

#8
def decorator(func):
    def wrapper():
        print("Login Successful")
        func()
    return wrapper
@decorator
def py():
    print("Welcome User")
py()

#9
def decorator(func):
    def wrapper(*args, **kwargs):
        print("Function Started")
        result = func(*args, **kwargs)
        print("Function Completed")
        return result
    return wrapper
@decorator
def py(a, b, c=0):
    return a + b + c
print(py(10, 20))
print(py(10, 20, c=30))

#10
import time
def decorator(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print("Execution Time:", end - start, "seconds")
        return result
    return wrapper
@decorator
def py():
    time.sleep(2)
    print("Hello Python")
py()

#11
def decorator(func):
    def wrapper(n):
        if n > 0:
            return func(n)
        else:
            return "Negative number not allowed"
    return wrapper
@decorator
def py(n):
    return f"Number is {n}"
print(py(10))
print(py(-5))

#12
def decorator(func):
    def wrapper(role):
        if role == "admin":
            return func(role)
        else:
            return "Access Denied"
    return wrapper
@decorator
def py(role):
    return "Welcome Admin"
print(py("admin"))
print(py("user"))

#13
def decorator(func):
    count = 0
    def wrapper():
        nonlocal count
        count += 1
        print("Function Called:", count, "times")
        return func()
    return wrapper
@decorator
def py():
    print("Hello Python")
py()
py()
py()

#14
def decorator(func):
    def wrapper():
        result = func()
        if result % 2 == 0:
            return "Even"
        else:
            return "Odd"
    return wrapper
@decorator
def py():
    return 15
print(py())

#15
def decorator1(func):
    def wrapper():
        print("Good Morning")
        func()
    return wrapper
def decorator2(func):
    def wrapper():
        print("Welcome to Python")
        func()
    return wrapper
@decorator1
@decorator2
def py():
    print("Hello User")
py()
