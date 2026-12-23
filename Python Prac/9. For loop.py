"""
For loop:

Questions:
1. Prime Numbers in a List
2. Armstrong Numbers in a Range
3. Find the Second Largest Number
4. Remove Duplicates
5. Find Common Elements
6. Frequency of Each Element
7. Separate Even and Odd Numbers

"""

#1
def py(n):
    count = 0
    for num in n:
        if num > 1:
            prime = True
            for i in range(2, num):
                if num % i == 0:
                    prime = False
            if prime:
                count += 1
    return count
n = [2, 4, 5, 8, 11, 15, 17, 20, 23]
print(py(n))

#2
def py(n):
    for num in range(1, n + 1):
        digits = str(num)
        power = len(digits)
        total = 0
        for digit in digits:
            total += int(digit) ** power
        if total == num:
            print(num)
n = 500
py(n)

#3
def py(n):
    largest = n[0]
    second = n[0]
    for i in n:
        if i > largest:
            largest = i
    for i in n:
        if i > second and i < largest:
            second = i
    return second
n = [45, 12, 89, 23, 7, 56, 89]
print(py(n))

#4
def py(n):
    new = []
    for i in n:
        if i not in new:
            new.append(i)
    return new
n = [10, 20, 10, 30, 20, 40, 50, 30]
print(py(n))

#5
def py(a, b):
    result = []
    for i in a:
        if i in b and i not in result:
            result.append(i)
    return result
a = [10, 20, 30, 40, 50]
b = [30, 40, 60, 70, 80]
print(py(a, b))

#6
def py(n):
    result = {}
    for i in n:
        if i in result:
            result[i] += 1
        else:
            result[i] = 1
    return result
n = [10, 20, 10, 30, 20, 10, 40]
print(py(n))

#7
def py(n):
    even = []
    odd = []
    for i in n:
        if i % 2 == 0:
            even.append(i)
        else:
            odd.append(i)
    return even, odd
n = [10, 15, 20, 25, 30, 35, 40]
print(py(n))
