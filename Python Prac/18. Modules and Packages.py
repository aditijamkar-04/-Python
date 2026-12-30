"""
Modules and Packages:

1. What is a Module?
A Module is a Python file containing reusable code such as functions, variables and classes.
EX:
# In calculator.py
def add(a, b):
    return a + b
def sub(a, b):
    return a - b

# In other file
import calculator
print(calculator.add(10, 20))
print(calculator.sub(20, 10))

2. Types of Modules
  1. Built-in Modules:
  - math
  - random
  - datetime
  - os
  - sys
  2. User-defined Modules
  3. Third-party Modules (EX: NumPy, Pandas, Matplotlib, Flask)

3. Syntax:
-import math
print(math.sqrt(25))
- from math import sqrt
print(sqrt(36))
- import math as m
print(m.factorial(5))
- from math import *
print(sqrt(49))

4. Packages:
MyProject/
│
├── main.py
│
└── mypackage/
    ├── __init__.py
    ├── calculator.py
    └── student.py

Questions:

Q1. Math Module
Use math module to calculate:
- Square root of 144
- Factorial of 5
Q2. Random Module
Generate a random integer between 1 and 100 using random module.
Q3. Alias Import
Import math using alias m and calculate the cube root of 125 using math.pow().
Q4. Import Specific Function
Import only pi from the math module and calculate the area of a circle with radius 7.
Q5. Datetime Module
Use datetime module to display:
- Current date
- Current year
- Current month
Q6. User-defined Module
Create two Python files:
calculator.py
- Create an add() function.
- Create a multiply() function.
main.py
- Import calculator.
- Call both functions.
Q7. Calculate Square Root and Ceiling
Use math module to calculate:
- Square root of 81
- Ceiling value of 12.3
- Floor value of 12.9
Q8. Generate Random OTP
Use random module to generate a 6-digit OTP.
Expected Output: Any random six-digit number, for example 482913.
Q9. Random Choice
Given a list of fruits, randomly select one fruit using the random module.
Q10. Calculate Age
Use datetime module to calculate a person's age.
Assume:
- Birth year = 2004
- Current year = obtained using datetime.
Q11. Check Leap Year
Use calendar module to check whether 2024 is a leap year.
Q12. Current Working Directory
Use os module to display the current working directory.
Q13. Calculate GCD
Use math module to find the GCD of 48 and 18.
Q14. Calculate LCM
Use math module to find the LCM of 12 and 18.
Q15. Random Password Generator
Use random module to generate a random number between 1000 and 9999.
Q16. Today's Date and Time
Use datetime module to display:
- Current date
- Current time
- Current year
Q17. Check Weekday
Use datetime module to find the weekday number for 30 December 2026.
Q18. List All Files and Folders
Use os module to display all files and folders in the current working directory.

"""

#1
import math
print(math.sqrt(144))
print(math.factorial(5))

#2
import random
print(random.randint(1, 100))

#3
import math as m
print(m.pow(125, 1/3))

#4
from math import pi
r = 7
Area = pi*r*r
print(Area)

#5
import datetime
today = datetime.datetime.now()
print(today.date())
print(today.year)
print(today.month)

#6
# File 1: calculator.py
def add(a, b):
    return a + b
def mul(a, b):
    return a * b

#File 2: main.py
import calculator
a = 10
b = 20
print(calculator.add(a, b))
print(calculator.mul(a, b))

#7
import math
print(math.sqrt(81))
print(math.ceil(12.3))
print(math.floor(12.9))

#8
import random
print(random.randint(100000, 999999))

#9
import random
fruits = ["Apple", "Mango", "Banana", "Orange", "Grapes"]
print(random.choice(fruits))

#10
import datetime
today = datetime.datetime.now()
birth_year = 2004
age = today.year - birth_year
print(age)

#11
import calendar
print(calendar.isleap(2024))

#12
import os
print(os.getcwd())

#13
import math
print(math.gcd(48,18))

#14
import math
print(math.lcm(12,18))

#15
import random
print(random.randint(1000 , 9999))

#16
import datetime
today=datetime.datetime.now()
print(today.date())
print(today.time())
print(today.year)

#17
import datetime
date = datetime.date(2026, 12, 30)
print(date.weekday())

#18
import os
print(os.listdir())
