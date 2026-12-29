"""

4. **kwargs (keyword arguments)
5. Lambda Functions
6. Recursive Functions



Questions:

4. **kwargs (keyword arguments)
EX:
def py(**kwargs):
    return kwargs
print(py(name="Rahul", age=22, city="Pune"))

EX:
def py(**kwargs):
    print(kwargs)          # Complete dictionary
    print(kwargs.keys())   # Only keys
    print(kwargs.values()) # Only values
    print(kwargs.items())  # Key-value pairs
    
Q16. Display All Student Details
Q17. Count Total Keyword Arguments
Q18. Find Sum of All Numeric Values
Q19. Find the Highest Marks
Q20. Separate Even and Odd Values
Q21. Create Employee Profile
Return only the employee details in dictionary format.

5. Lambda Function
It is a small, anonymous function.Insted of using def it uses lambda function
Syntax:
 lambda arguments: expression
Normally:
def py(a, b):
    return a + b
print(py(10, 20))
EX:
py = lambda a, b: a + b
print(py(10, 20))

Q22. Find Square
Create a lambda function to find the square of a number.
Q23. Find Sum of Two Numbers
Q24. Check Even or Odd
Q25. Find Largest of Two Numbers
Do not use max().
Q26. Calculate Simple Interest
Q27. Convert Celsius to Fahrenheit

6. Recursive Functions
Recursion is a programming technique in which a function calls itself repeatedly until a specific condition is met.
EX:
def py(n):
    if n == 0:   # Base Condition
        return   # Recursive Call
    print(n)
    py(n-1)
py(5)

Q28. Print Numbers from N to 1
Use recursion to print numbers from 5 to 1.
Q29. Print Numbers from 1 to N
Use recursion to print numbers from 1 to 5.
Q30. Find Sum of First N Natural Numbers
Example: N = 5
1+2+3+4+5=15
Q31. Find Factorial of a Number
Example: N = 6
Q32. Find Power of a Number
Calculate 2**5 using recursion.
Q33. Reverse a Number
Reverse 1234 using recursion.

"""

#16
def py(**kwargs):
    return kwargs
print(py(name="Rahul", age=22, city="Pune", course="AI"))

#17
def py(**kwargs):
  return len(kwargs)
print(py(name="Amit", age=24, city="Mumbai"))

#18
def py(**kwargs):
  sum=0
  for i in kwargs.values():
    sum+=i
  return sum
print(py(a=10, b=20, c=30, d=40))

#19
def py(**kwargs):
    highest=0
    for i in kwargs.values():
    if i>highest:
      highest=i
  return highest
print(py(Math=85, Science=92, English=78, Python=95))

#20
def py(**kwargs):
  even=[]
  odd=[]
  for i in kwargs.values():
    if i%2==0:
      even.append(i)
    else:
      odd.append(i)
  return even,odd
print(py(a=10, b=15, c=20, d=25, e=30))

#21
def py(**kwargs):
  return kwargs
print(py(name="Aditi", role="Data Analyst", salary=35000, city="Pune"))

#22
py = lambda n: n**2
print(py(6))

#23
py=lambda a,b: a+b
print(py(15, 25))

#24
py =lambda n: "Even" if n%2==0 else "Odd"
print(py(17))

#25
py=lambda a,b:a if a>b else b
print(py(45, 78))

#26
py=lambda p,r,t:(p*r*t)/100
print(py(10000, 5, 2))

#27
py=lambda c: (c*9/5)+32
print(py(25))

#28
def py(n):
    if n==0:
        return 
    else:
      print(n)
      py(n-1) 
print(py(5))

#29
def py(n):
    if n==0:
        return 
    else:
       py(n-1) 
       print(n)
print(py(5))

#30
def py(n):
    if n==1:
        return n
    else:
      return n + py(n-1) 
print(py(5))

#31
def py(n):
  if n==1:
    return n
  else:
    return n* py(n-1)
print(py(6))

#32
def py(a,b):
  if b==0:
    return 1
  return a * py(a, b-1)
print(py(2,5))

#33
def py(n):
    if n == 0:
        return rev
    rev = rev * 10 + n % 10
    return py(n // 10, rev)
print(py(1234))
