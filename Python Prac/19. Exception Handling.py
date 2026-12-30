"""
1. Exception Handling:
If error comes while python program executes 
keywords: try,except,else,finally,raise 
EX: 
a = 10
b = 0
print(a / b)    # ZeroDivisionError

Questions:
Q1. Handle Division Error
Create a function py(a, b).
- Divide a by b.
- If division by zero occurs, handle the exception.
- Return "Cannot divide by zero".
Q2. Handle ValueError
Create a function py(n).
- Convert the given value into an integer.
- If conversion fails, handle the exception.
- Return "Invalid Number".
Q3. Handle Multiple Exceptions
Create a function py(a, b).
- Divide a by b.
- Handle both ZeroDivisionError and TypeError.
- Return "Division by zero" for the first error.
- Return "Invalid data type" for the second error.
Q4. Use try-except-else
Create a function py(a, b).
- Divide a by b.
- Handle ZeroDivisionError.
- If no error occurs, return "Division Successful" along with the result.
Q5. Use finally
Create a function py(n).
- Convert n into an integer.
- Handle ValueError.
- Use finally to print "Program Completed".
Q6. Use raise
Create a function py(age).
- If age is less than 18, raise a ValueError.
- Handle that error using except.
- Otherwise return "Eligible to Vote".
Q7. Nested Exception Handling
Create a function py(a, b).
- Use nested try-except.
- First, convert both values into integers.
- Then divide a by b.
- Handle ValueError and ZeroDivisionError separately.
Q8. Handle IndexError
Create a function py(n, index).
- Access the list element using the given index.
- Handle IndexError.
- If index is invalid, return "Index Not Found".
Q9. Custom Exception
Create a custom exception named InsufficientBalanceError.
Create a function py(balance, withdrawal).
- If withdrawal amount is greater than balance, raise your custom exception.
- Handle that exception.
- Otherwise return the remaining balance.
Q10. Student Marks Validation
Create a function py(marks).
- If marks are less than 0 or greater than 100, raise a ValueError.
- Handle the exception.
- If marks are 40 or above, return "Pass".
- Otherwise return "Fail".

"""

#1
def py(a, b):
    try:
        c = a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"
    else:
        return c
print(py(10, 2))
print(py(10, 0)) 

#2
def py(n):
    try:
        return int(n)
    except ValueError:
        return "Invalid Number"
print(py("123"))
print(py("abc"))

#3
def py(a, b):
    try:
        c = a / b
    except ZeroDivisionError:
        return "Division by zero"
    except TypeError:
        return "Invalid data type"
    else:
        return c
print(py(20, 5))
print(py(20, 0))
print(py(20, "5"))

#4
def py(a,b):
  try:
    c=a/b
  except ZeroDivisionError:
    return "Cannot divide by zero"
  else:
    return "Division Successful",c
py(20, 5) 
py(20, 0) 

#5
def py(n):
    try:
        print(int(n))
    except ValueError:
        print("Invalid Number")
    finally:
        print("Program Completed")
py("100")
py("abc")

#6
def py(age):
  try:
    if age<18:
      raise ValueError("Age must be 18 or above")
  except ValueError:
      return "Age must be 18 or above"
  else:
      return "Eligible to Vote"
py(20)
py(15)

#7
def py(a, b):
    try:
        try:
            a = int(a)
            b = int(b)
        except ValueError:
            return "Invalid Number"
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"
print(py("20", "5"))
print(py("abc", "5"))
print(py("20", "0"))

#8
def py(n, index):
    try:
        return n[index]
    except IndexError:
        return "Index Not Found"
print(py([10, 20, 30, 40], 2))
print(py([10, 20, 30, 40], 7))

#9
class InsufficientBalanceError(Exception):
    pass
def py(balance, withdrawal):
    try:
        if withdrawal > balance:
            raise InsufficientBalanceError
        return balance - withdrawal
    except InsufficientBalanceError:
        return "Insufficient Balance"
print(py(10000, 3000))
print(py(5000, 8000))

#10
def py(marks):
    try:
        if marks < 0 or marks > 100:
            raise ValueError
        if marks >= 40:
            return "Pass"
        else:
            return "Fail"
    except ValueError:
        return "Invalid Marks"
print(py(85))
print(py(30))
print(py(120))
print(py(-5))

