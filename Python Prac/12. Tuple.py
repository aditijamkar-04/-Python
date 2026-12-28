"""
1. What is a Tuple?
A Tuple is an ordered collection of elements that cannot be changed after creation.
Tuple is Ordered, Immutable ,Allows duplicate,Allows diff data types, support indexing and slicing,etc.
EX:
t = (10, 20, 30, 40)
print(t)
print(type(t))


Questions:
Q1. Sum of Tuple Elements
Find the sum without using sum().
Q2. Count Even and Odd Numbers
Count how many even and odd numbers are present in a tuple.
Q3. Find Largest and Smallest Element
Find both without using max() or min().
Q4. Convert Tuple into List
Convert the given tuple into a list and return it.
Q5. Find the Second Largest Element
Find the second largest distinct element without using sort(), sorted() or max().
Q6. Remove Duplicate Elements
Remove duplicate elements from a tuple without using set().
Q7. Find Common Elements
Find common elements between two tuples without using set().
Q8. Reverse a Tuple
Reverse a tuple without using slicing or reversed().
Q9. Find Frequency of Each Element
Count how many times each element appears in a tuple. Don't use count().
Q10. Find the Third Largest Distinct Element
Find the third largest distinct number without using sort(), sorted() or max().
Q11. Flatten a Nested Tuple
Convert a nested tuple into a single tuple.
Q12. Find the Element with Maximum Frequency
Find the element that appears most frequently without using count().
Q13. Swap First and Last Elements
Swap the first and last elements of a tuple.
Q14. Check Whether Two Tuples Are Equal
Check whether two tuples contain exactly the same elements in the same order.
Q15. Create a Tuple of Squares
Create a new tuple containing the square of every element without using list comprehension.


"""

#1
def py(t):
  return (t[0]+t[1]+t[2]+t[3]+t[4])
t = (10, 20, 30, 40, 50)
print(py(t))

#or 
def py(t):
    total = 0
    for i in t:
        total += i
    return total

#2
def py(t):
  even =0
  odd=0
  for i in t:
    if i%2==0:
      even+=1
    else:
      odd+=1
  return even , odd
t = (10, 15, 20, 25, 30, 35, 40)
print(py(t))

#3
def py(t):
  r= tuple(sorted(t))
  return r[0],r[-1]
t = (45, 12, 89, 23, 7, 56)
print(py(t))

#or
def py(t):
    largest = t[0]
    smallest = t[0]
    for i in t:
        if i > largest:
            largest = i
        if i < smallest:
            smallest = i
    return largest, smallest
t = (45, 12, 89, 23, 7, 56)
print(py(t))

#4
def py(t):
  return list(t)
t = (10, 20, 30, 40, 50)
print(py(t))

#5
def py(t):
    largest = t[0]
    second = None
    for i in t:
        if i > largest:
            second = largest
            largest = i
        elif i < largest:
            if second is None or i > second:
                second = i
    return second
t = (45, 12, 89, 23, 7, 56, 89)
print(py(t))

#6
def py(t):
    result = ()
    for i in t:
        if i not in result:
            result += (i,)
    return result

t = (10, 20, 10, 30, 20, 40, 50)
print(py(t))

#7
def py(a, b):
    result = ()
    for i in a:
        if i in b and i not in result:
            result += (i,)
    return result
a = (10, 20, 30, 40, 50)
b = (30, 40, 60, 70, 80)
print(py(a, b))

#8
def py(t):
  return t[::-1]
t = (10, 20, 30, 40, 50)
print(py(t))
#or
def py(t):
    result = ()
    for i in t:
        result = (i,) + result
    return result
t = (10, 20, 30, 40, 50)
print(py(t))

#9
def py(t):
    result = {}
    for i in t:
        if i in result:
            result[i] += 1
        else:
            result[i] = 1
    return result
t = (10, 20, 10, 30, 20, 10, 40)
print(py(t))

#10
def py(t):
    first = None
    second = None
    third = None
    for i in t:
        if i == first or i == second or i == third:
            continue
        if first is None or i > first:
            third = second
            second = first
            first = i
        elif second is None or i > second:
            third = second
            second = i
        elif third is None or i > third:
            third = i
    return third
t = (45, 12, 89, 23, 7, 56, 89, 67)
print(py(t))  

#11
def py(t):
  return (t[0]+t[1]+t[2])
t = ((10, 20), (30, 40), (50, 60))
print(py(t))
#or
def py(t):
    result = ()
    for i in t:
        for j in i:
            result += (j,)
    return result
t = ((10, 20), (30, 40), (50, 60))
print(py(t))

#12
def py(t):
      result = {}
    for i in t:
        if i in result:
            result[i] += 1
        else:
            result[i] = 1
    return max(result)
t = (10, 20, 10, 30, 20, 10, 40, 20, 10)
print(py(t))

#13
def py(t):
    result = (t[-1],)
    for i in range(1, len(t) - 1):
        result += (t[i],)
    result += (t[0],)
    return result
t = (10, 20, 30, 40, 50)
print(py(t))

#14
def py(a, b):
  return a==b
a = (10, 20, 30, 40)
b = (10, 20, 30, 40)
print(py(a, b))

#15
def py(t):
    result = ()
    for i in t:
        result += (i ** 2,)
    return result
t = (2, 3, 4, 5, 6)
print(py(t))
