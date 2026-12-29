"""

7. Scope – Local and Global Variables
Local variable : create inside the function
EX:
def py():
    x = 10
    print(x)
py()

Global variable : create outside the function
EX:
x = 100
def py():
    print(x)
py()
print(x)

Ques:
Q34. Local Variable
Create a function with a local variable a = 20 and return its value.
Expected Output: 20
Q35. Global Variable
Create a global variable a = 100. Access it inside a function and return it.
Expected Output: 100
Q36. Local and Global Difference
a = 50
def py():
    a = 20
    return a
print(py())
print(a)
Predict both outputs. Code execute करण्याआधी विचार कर!
Q37. Modify Global Variable
Create a global variable a = 10. Change its value to 50 inside a function using global.
Expected Output: 50
Q38. Function Counter
Create a global variable count = 0. Each time the function is called, increase count by 1 using global.
py()
py()
py()
print(count)
Expected Output: 3
Q39. Local Variable Error – Predict Output
def py():
    a = 25
py()
print(a)
What will happen? Explain why.

8. Advanced Function-based Problems
- Functions (def)
- Parameters and arguments
- return
- if-else
- for loops
- Lists and dictionaries
- *args and **kwargs

Questions:
Q40. Student Result Analysis
Create a function that accepts a list of marks and returns:
- Total marks
- Average marks
- Highest marks
- Lowest marks
Q41. Employee Salary Analysis
Create a function that accepts employee salaries using *args.
Return:
- Total salary
- Average salary
- Number of employees receiving salary above 30000
Q42. Character Frequency
Create a function that accepts a string and returns a dictionary containing the frequency of each character.
Ignore spaces.
Q43. Separate Student Results
Create a function that accepts student names and marks using **kwargs.
- Marks greater than or equal to 40 → Pass
- Marks below 40 → Fail
Return two lists.
Q44. Find Second Largest Number
Create a function that accepts a list and returns the second largest distinct number.
Restrictions:
- Do not use max()
- Do not use sort() or sorted()
Q45. Shopping Bill Calculator
Create a function that accepts item prices using *args and calculates:
- Total bill
- Discount (10% if total is greater than or equal to ₹5,000; otherwise 0%)
- Final bill
Expected Output:
(6300, 630.0, 5670.0)

"""

#34
def py():
    a = 20
    return a
print(py())

#35
a = 100
def py():
    return a
print(py())

#36
a = 50
def py():
    a = 20
    return a
print(py())
print(a)
# O/p: Local variable = 20 , Global variable = 50

#37
a = 10
def py():
  global a
  a=50
py()
print(a)

#38
count=0
def py():
  global count
  count+=1
py()
py()
py()
print(count)

#39
def py():
    a = 25
py()
print(a)
# o/p: a is a local variable, so it cannot be accessed outside the function. 
  # Therefore, Python raises a NameError

#40
def py(marks):
    total = 0
    for i in marks:
        total += i
    avg = total / len(marks)
    highest = max(marks)
    lowest = min(marks)
    return total, avg, highest, lowest
print(py([85, 90, 75, 95, 80]))

#41
def py(*args):
    total = 0
    no_of_emp = 0
    for i in args:
        total += i
        if i > 30000:
            no_of_emp += 1
    avg = total / len(args)
    return total, avg, no_of_emp
print(py(25000, 35000, 40000, 28000, 50000))

#42
def py(n):
    result = {}
    for i in n:
        if i != " ":
            if i not in result:
                result[i] = 1
            else:
                result[i] += 1
    return result
print(py("hello world"))

#43
def py(**kwargs):
    passed = []
    failed = []
    for name, marks in kwargs.items():
        if marks >= 40:
            passed.append(name)
        else:
            failed.append(name)
    return passed, failed
print(py(Rahul=85, Amit=32, Priya=75, Sneha=25, Kiran=60))

#44
def py(n):
    largest = n[0]
    second = None
    for i in n:
        if i > largest:
            second = largest
            largest = i
        elif i < largest:
            if second is None or i > second:
                second = i
    return second
print(py([45, 12, 89, 23, 89, 56, 78]))

#45
def py(*args):
    total = 0
    for i in args:
        total += i
    if total >= 5000:
        discount = total * 10 / 100
    else:
        discount = 0
    final_bill = total - discount
    return total, discount, final_bill
print(py(1500, 2000, 1800, 1000))
