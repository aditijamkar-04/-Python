"""
1. What is a Set?
A Set is an unordered collection of unique elements.
EX:
s = {10, 20, 30, 40, 10, 20}
print(s)
print(type(s))

Questions:
Q1. Remove Duplicates from a List
Convert a list into a set to remove duplicate elements.
Q2. Find Common Elements
Find common elements between two sets.
Q3. Find Unique Elements
Find elements that are present in the first set but not in the second set.
Q4. Check Subset
Check whether all elements of the first set are present in the second set.
Q5. Find Symmetric Difference
Find elements that are present in either set but not in both.
Q6. Check Disjoint Sets
Check whether two sets have no common elements.
Q7. Find Common Elements in Three Sets
Find elements that are common in all three sets.
Q8. Remove Common Elements from Both Sets
Remove elements that are common in both sets. Return the remaining elements from both sets as two separate sets.
Q9. Find All Unique Elements from Multiple Lists
Combine three lists and return only unique elements using a set.
Q10. Find Elements Present in Exactly One Set
Given three sets, find elements that appear in exactly one of the three sets.
Q11. Find the Largest and Smallest Element
Find the largest and smallest elements without using max() or min().
Q12. Find Missing Numbers
Given a set containing numbers from 1 to 10 with some missing numbers, find all missing numbers.
Q13. Check Whether Two Sets Are Equal Without Using ==
Write a function to check whether two sets contain exactly the same elements.
Q14. Find Elements Common to Exactly Two Sets
Given three sets, find elements that are present in exactly two sets, not all three.
Q15. Find All Possible Unique Elements
Given three lists, return a set containing all unique elements that appear in at least two lists.

"""

#1
def py(n):
  return set(n)
n = [10, 20, 10, 30, 20, 40, 50]
print(py(n))

#2
def py(a, b):
  return a&b
a = {10, 20, 30, 40, 50}
b = {30, 40, 60, 70, 80}
print(py(a, b))

#3
def py(a, b):
  return a-b
a = {10, 20, 30, 40, 50}
b = {30, 40, 60, 70}
print(py(a, b))

#4
def py(a, b):
  return a.issubset(b)
a = {10, 20}
b = {10, 20, 30, 40, 50}
print(py(a, b))

#5
def py(a, b):
  return a.symmetric_difference(b)
a = {10, 20, 30, 40, 50}
b = {30, 40, 60, 70, 80}
print(py(a, b))

#6
def py(a, b):
  return a.isdisjoint(b)
a = {10, 20, 30}
b = {40, 50, 60}
print(py(a, b))

#7
def py(a, b, c):
  return a&b&c
a = {10, 20, 30, 40, 50}
b = {20, 30, 60, 70}
c = {20, 30, 80, 90}
print(py(a, b, c))

#8
def py(a, b):
    common = a & b
    first = a - common
    second = b - common
    return first, second
a = {10, 20, 30, 40}
b = {30, 40, 50, 60}
print(py(a, b))

#9
def py(a, b, c):
    result = set(a) | set(b) | set(c)
    return result
a = [10, 20, 30, 40]
b = [30, 40, 50, 60]
c = [50, 60, 70, 80]
print(py(a, b, c))

#10
def py(a, b, c):
    only_a = a - (b | c)
    only_b = b - (a | c)
    only_c = c - (a | b)
    return only_a | only_b | only_c
a = {10, 20, 30, 40}
b = {30, 40, 50, 60}
c = {40, 60, 70, 80}
print(py(a, b, c))

#11
def py(s):
  min=s[0]
  max=s[0]
  for i in s:
    if i>max:
      max=i
    elif i<min:
      min=i
  return min , max
s = {45, 12, 89, 23, 7, 56}
print(py(s))

#12
def py(s):
    numbers = set(range(1, 11))
    return numbers - s
s = {1, 2, 4, 6, 7, 9, 10}
print(py(s))

#13
def py(a, b):
    return len(a) == len(b) and a.issubset(b)
a = {10, 20, 30, 40}
b = {40, 30, 20, 10}
print(py(a, b))

#14
def py(a, b, c):
    common = (a & b) | (a & c) | (b & c)
    all_three = a & b & c
    return common - all_three
a = {10, 20, 30, 40}
b = {20, 30, 50, 60}
c = {30, 40, 60, 70}
print(py(a, b, c))

#15
def py(a, b, c):
    A = set(a)
    B = set(b)
    C = set(c)
    return (A & B) | (A & C) | (B & C)
a = [10, 20, 30, 40]
b = [20, 30, 50, 60]
c = [30, 50, 70, 80]
print(py(a, b, c))
