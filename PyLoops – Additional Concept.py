"""
Python Loops – Additional Concepts:

1. break
2. continue
3. pass
4. Nested For Loop

Questions:
Level 1 – Basic
Q1. Stop at a Specific Number
Print numbers from 1 to 20. Stop the loop when the number reaches 12.

Q2. Skip Multiples of 3
Print numbers from 1 to 20, but skip all numbers divisible by 3.

Q3. Use pass Statement
Print numbers from 1 to 10. Use pass when the number is 5, and print all numbers.

Level 2 – Intermediate
Q4. Search a Number
Given a list, search for number 30. Stop the loop when you find it.
numbers = [10, 20, 15, 30, 40, 50]

Q5. Skip Negative Numbers
Print only positive numbers from the given list. Skip negative numbers and zero.
numbers = [10, -5, 20, 0, -8, 30, 15]

Q6. Print a Number Pattern
Use nested for loops to print this pattern:
*
**
***
****
*****

Level 3 – Advanced
Q7. Find the First Even Number
Given a list, print numbers until the first even number is found. Stop the loop after finding it.
numbers = [11, 15, 21, 24, 35, 40]

Q8. Multiplication Tables
Use nested for loops to print multiplication tables from 1 to 5. Each table should contain multiples from 1 to 10.

Q9. Skip a Specific Row
Use nested for loops to print a 5 × 5 number pattern. Skip the third row completely.

Q10. Number Triangle
Use nested for loops to print the following pattern:
1
12
123
1234
12345
"""

#1
i=1
while i<=20:
  if i==12:
    break
  print(i)
  i+=1

#2
i = 1
while i <= 20:
    if i % 3 == 0:
        i += 1
        continue
    print(i)
    i += 1

#3
for i in range(1,11):
  if i==5:
    pass
  print(i)

#4
numbers = [10, 20, 15, 30, 40, 50]
for i in numbers:
    if i == 30:
        print("Number found:", i)
        break

#5
numbers = [10, -5, 20, 0, -8, 30, 15]
for i in numbers:
    if i <= 0:
        continue
    print(i)

#6
n=int(input("n:"))
i=1
while i<=n:
  j=1
  while j<=i:
    print("*",end=" ")
    j+=1
  print()
  i+=1

#7
numbers = [11, 15, 21, 24, 35, 40]
for i in numbers:
    if i % 2 == 0:
        print("First even number:", i)
        break

#8
i = 1
while i <= 5:
    j = 1
    while j <= 10:
        print(i, "x", j, "=", i*j)
        j += 1
    print()
    i += 1

#9
i = 1
while i <= 5:
    if i == 3:
        i += 1
        continue
    j = 1
    while j <= 5:
        print(i, end=" ")
        j += 1
    print()
    i += 1

#10
n=int(input("n:"))
i=1
while i<=n:
  j=1
  while j<=i:
    print(j,end=" ")
    j+=1
  print()
  i+=1
