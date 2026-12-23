"""
for loop:
Syntax:
for variable in sequence:
    statement
EX:
for i in range(1, 6):
    print(i)



Questions:
1. Print numbers from 1 to n
2. Sum of Natural Numbers
3. Multiplication Table
4. Factorial of a Number
5. Count Even and Odd Numbers
6. Find the Largest and Smallest Number in a List
7. Calculate the Product
8. Count Positive, Negative and Zero
9. Calculate the Average
"""

#1
def py(n):
    for i in range(1, n + 1):
        print(i)
n = 10
py(n)

#2
def py(n):
  sum=0
  for i in range(1,n+1):
    sum+=i
  return sum
n=10
py(n)

#3
def py(n):
  for i in range(1,11):
    print(n,"x",i,"=",n*i)
n = 5
py(n)

#4
def py(n):
  fact=1
  for i in range(1,n+1):
    fact*=i
  return fact
n = 5
print(py(n))

#5
def py(n):
  even=0
  odd=0
  for i in n:
    if i%2==0:
      even+=1
    else:
      odd+=1
  return even,odd
n= [10, 15, 20, 25, 30, 35, 40]
print(py(n))

#6
def py(n):
    largest = n[0]
    smallest = n[0]
    for i in n:
        if i > largest:
            largest = i
        if i < smallest:
            smallest = i
    return largest,smallest
n = [45, 12, 89, 23, 7, 56]
print(py(n))

#7
def py(n):
    product = 1
    for i in n:
        product *= i
    return product
n = [2, 3, 4, 5]
print(py(n))

#8
def py(n):
    positive = 0
    negative = 0
    zero = 0
    for i in n:
        if i > 0:
            positive += 1
        elif i < 0:
            negative += 1
        else:
            zero += 1
    return positive, negative, zero
n = [10, -5, 0, 20, -8, 0, 15]
print(py(n))

#9
def py(n):
    total = 0
    for i in n:
        total += i
    return total / len(n)
n = [10, 20, 30, 40, 50]
print(py(n))
