"""
Python-Lists:
List is a type that stores multiple values in one variable
List is ordered, Mutable, Allows Duplicate, Allows Different Data Types(int,Float,String)
EX:
numbers = [10, 20, 30, 40, 50]
print(numbers)
print(type(numbers))

Important List Methods
Method	    Purpose
append()	  Add one element at end
extend()	  Add multiple elements
insert()	  Add element at specific position
remove()	  Remove specified value
pop()	      Remove element by index
sort()	    Sort the list
reverse()	  Reverse the list
index()	    Find element position
count()	    Count occurrences
clear()	    Remove all elements

Questions:
Q1. Find the Sum
Write a function to calculate the sum of all elements in a list without using sum().
Q2. Find Even and Odd Numbers
Write a function to separate even and odd numbers into two different lists.
Q3. Find the Largest and Smallest
Write a function to find the largest and smallest numbers without using max() and min().
Q4. Remove Duplicates
Write a function to remove duplicate elements without using set().
Q5. Find the Second Largest Number
Write a function to find the second largest distinct number without using sort() or max().
Q6. Find Common Elements
Write a function to find common elements between two lists without using set().
Q7. Count Frequency of Each Element
Write a function to count how many times each element appears without using count().
Q8. Reverse a List
Write a function to reverse a list without using reverse() or slicing.
Q9. Move All Zeros to the End
Write a function to move all zeros to the end of a list while maintaining the order of other numbers.
Q10. Find the Second Smallest Distinct Element
Write a function to find the second smallest distinct number without using sort(), min() or max().
Q11. Rotate a List to the Right
Rotate the list to the right by 2 positions without using slicing.
Q12. Find Missing Number
A list contains numbers from 1 to 6, but one number is missing. Find that number.
Q13. Find Pairs with a Given Sum
Find all pairs whose sum is equal to 10. Don't use set().
Q14. Merge Two Lists Without Duplicates
Merge two lists and keep only unique elements. Don't use set().
Q15. Find the Longest Consecutive Sequence
Find the length of the longest sequence of consecutive numbers in a list.

"""

#1
def py(n):
  sum=0
  for i in n:
    sum+=i
  return sum
n = [10, 20, 30, 40, 50]
print(py(n))

#2
def py(n):
  even=[]
  add=[]
  for i in n:
    if i%2==0:
      even.append(i)
    else:
      odd.append(i)
  return even , odd
n = [10, 15, 20, 25, 30, 35]
print(py(n))

#3
def py(n):
    largest = n[0]
    smallest = n[0]
    for i in n:
        if i > largest:
            largest = i
        if i < smallest:
            smallest = i
    return largest, smallest
n = [45, 12, 89, 23, 7, 56]
print(py(n))

#4
def py(n):
  duplicate=[]
  for i in n:
    if i not in duplicate:
      duplicate.append(i)
  return duplicate
n = [10, 20, 10, 30, 20, 40, 50]
print(py(n))

#5
def py(n):
    largest = n[0]
    for i in n:
        if i > largest:
            largest = i
    second = n[0]
    for i in n:
        if i > second and i < largest:
            second = i
    return second
n = [45, 12, 89, 23, 7, 56, 89]
print(py(n))

#6
def py(a, b):
    common = []
    for i in a:
        if i in b:
            common.append(i)
    return common
a = [10, 20, 30, 40, 50]
b = [30, 40, 60, 70, 80]
print(py(a, b))

#7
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

#8
def py(n):
    result = []
    for i in n:
        result.insert(0, i)
    return result
n = [10, 20, 30, 40, 50]
print(py(n))

#9
def py(n):
    result = []
    zero_count = 0
    for i in n:
        if i == 0:
            zero_count += 1
        else:
            result.append(i)
    for i in range(zero_count):
        result.append(0)
    return result
n = [0, 10, 0, 20, 30, 0, 40]
print(py(n))

#10
def py(n):
    smallest = n[0]
    for i in n:
        if i < smallest:
            smallest = i
    second = None
    for i in n:
        if i > smallest:
            if second is None or i < second:
                second = i
    return second
n = [45, 12, 89, 23, 7, 56]
print(py(n))

#11
def py(n):
    for i in range(2):
        last = n.pop()
        n.insert(0, last)
    return n
n = [10, 20, 30, 40, 50]
print(py(n))

#12
def py(n):
    total = 0
    for i in range(1, 7):
        total += i
    current = 0
    for i in n:
        current += i
    return total - current
n = [1, 2, 4, 5, 6]
print(py(n))

#13
def py(n):
    result = []
    for i in range(len(n)):
        for j in range(i + 1, len(n)):
            if n[i] + n[j] == 10:
                result.append((n[i], n[j]))
    return result
n = [2, 4, 6, 8, 3, 7, 5]
print(py(n))

#14
def py(a, b):
    result = []
    for i in a:
        if i not in result:
            result.append(i)
    for i in b:
        if i not in result:
            result.append(i)
    return result
a = [10, 20, 30, 40]
b = [30, 40, 50, 60]
print(py(a, b))

#15
def py(n):
    n.sort()
    count = 1
    longest = 1
    for i in range(1, len(n)):
        if n[i] == n[i - 1] + 1:
            count += 1
        elif n[i] != n[i - 1]:
            count = 1
        if count > longest:
            longest = count
    return longest
n = [100, 4, 200, 1, 3, 2, 5]
print(py(n))
