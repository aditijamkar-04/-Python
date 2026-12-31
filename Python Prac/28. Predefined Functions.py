"""
Predefined Functions:
1. What are predefined functions?
Predefined functions are functions that Python already provides. We can use them directly without defining them ourselves.
Syntax:
function_name(arguments)

Important predefined functions
Function	  Purpose
print()	    Displays output
input()	    Accepts user input
type()	    Returns data type
len()	      Returns length
int()	      Converts to integer
float()	    Converts to float
str()	      Converts to string
bool()	    Converts to Boolean
sum()	      Calculates total
max()	      Returns largest value
min()	      Returns smallest value
sorted()	  Returns sorted list
abs()	      Returns absolute value
round()	    Rounds a number
pow()	      Calculates power
range()	    Generates a sequence
enumerate()	Returns index and value
zip()	      Combines iterables
map()	      Applies a function to each element
filter()	  Filters elements based on a condition
any()	      Checks whether at least one element is true
all()	      Checks whether all elements are true
isinstance()	Checks an object's type
eval()	    Evaluates a Python expression (use cautiously)

Level 1 – Basic (4 questions)
Q1. Find the length of a string using len().
Q2. Find the total, largest and smallest values in a list.
Q3. Sort a list in ascending and descending order.
Q4. Count how many elements are greater than 50 using filter().
Level 2 – Intermediate (5 questions)
Q5. Convert all numbers into their squares using map().
Q6. Find even numbers using filter().
Q7. Combine two lists using zip().
Q8. Display each element with its index using enumerate().
Q9. Check whether all numbers are positive using all()
Q10. Find the sum of squares of all even numbers.
Q11. Find students who scored at least 60 marks using filter() and zip().
Q12. Convert a list of numeric strings into integers using map().
Q13. Check whether at least one number is divisible by 5 using any().
Q14. Find the average marks using sum() and len().
Q15. Find the names of students who scored above the average.

"""

#1
def py(s):
    return len(s)
print(py("Artificial Intelligence"))

#2
def py(n):
    return sum(n), max(n), min(n)
print(py([10, 20, 30, 40, 50]))

#3
def py(n):
    return sorted(n), sorted(n, reverse=True)
print(py([40, 10, 30, 20]))

#4
def py(n):
    return len(list(filter(lambda x: x > 50, n)))
print(py([20, 60, 80, 30, 90]))

#5
def py(n):
    return list(map(lambda x: x ** 2, n))
print(py([2, 3, 4, 5]))

#6
def py(n):
    return list(filter(lambda x: x % 2 == 0, n))
print(py([10, 15, 20, 25, 30]))

#7
def py(a, b):
    return list(zip(a, b))
print(py(["Amit", "Rahul"], [85, 90]))

#8
def py(n):
    return list(enumerate(n, start=1))
print(py(["Python", "SQL", "ML"]))

#9
def py(n):
    return all(x > 0 for x in n)
print(py([10, 20, 30]))
print(py([10, -5, 30]))

#10
def py(n):
    even = filter(lambda x: x % 2 == 0, n)
    squares = map(lambda x: x ** 2, even)
    return sum(squares)
print(py([1, 2, 3, 4, 5, 6]))

#11
def py(names, marks):
    students = zip(names, marks)
    return list(filter(lambda x: x[1] >= 60, students))
print(py(["Amit", "Rahul", "Priya"], [45, 75, 90]))

#12
def py(n):
    return list(map(int, n))
print(py(["10", "20", "30", "40"]))

#13
def py(n):
    return any(x % 5 == 0 for x in n)
print(py([12, 17, 23, 30]))

#14
def py(marks):
    return sum(marks) / len(marks)
print(py([80, 75, 90, 85, 70]))

#15
def py(names, marks):
    avg = sum(marks) / len(marks)
    students = zip(names, marks)
    return list(filter(lambda x: x[1] > avg, students))
print(py(
    ["Amit", "Rahul", "Priya", "Sneha"],
    [50, 80, 90, 60]
))
