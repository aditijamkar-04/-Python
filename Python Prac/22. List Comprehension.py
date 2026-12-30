"""
Advanced Python:
List Comprehension:
List Comprehension is a short method to create a new list from an existing sequence
EX: 
# normal for loop:
numbers = [1, 2, 3, 4, 5]
result = []
for i in numbers:
    result.append(i ** 2)
print(result)

# Using List Comprehension:
numbers = [1, 2, 3, 4, 5]
result = [i ** 2 for i in numbers]
print(result)

Questions:
Q1. Create a List of Squares
Question: Given a list of numbers, create a new list containing squares of all numbers.
Q2. Create a List of Even Numbers
Question: Given a list, create a new list containing only even numbers.
Q3. Convert Strings into Uppercase
Question: Convert all strings in a list into uppercase.
Q4. Extract Length of Each Word
Question: Create a new list containing the length of each word.
Q5. Filter Positive Numbers
Question: Create a new list containing only positive numbers.
Q6. Separate Odd Numbers and Calculate Their Squares
Question: Select only odd numbers and calculate their squares.
Q7. Use If-Else in List Comprehension
Question: Create a new list:
- If number is even, store "Even".
- Otherwise, store "Odd".
Q8. Remove Empty Strings
Question: Remove all empty strings from a list.
Q9. Extract Numbers Greater Than 50 and Multiply by 2
Question: Select numbers greater than 50 and multiply them by 2.
Q10. Nested List Comprehension
Question: Given a nested list, create a single flat list.
Q11. Generate Multiplication Table
Question: Generate multiplication table of 5 using list comprehension.
Q12. Find Common Elements
Question: Given two lists, create a new list containing common elements.
Q13. Remove Duplicates
Question: Create a new list without duplicate elements while maintaining the original order.
Q14. Generate Pairs Using Nested List Comprehension
Question: Given two lists, generate all possible pairs.
Q15. Find Words Starting with a Vowel
Question: Given a list of words, create a new list containing only words that start with a vowel.

"""

#1
def py(n):
    return [i ** 2 for i in n]
print(py([1, 2, 3, 4, 5]))

#2
def py(n):
    return [i for i in n if i % 2 == 0]
print(py([10, 15, 20, 25, 30, 35]))

#3
def py(n):
    return [i.upper() for i in n]
print(py(["apple", "mango", "banana"]))

#4
def py(n):
    return [len(i) for i in n]
print(py(["Python", "Java", "SQL"]))

#5
def py(n):
    return [i for i in n if i > 0]
print(py([-10, 20, -5, 30, 0, 40]))

#6
def py(n):
    return [i ** 2 for i in n if i % 2 != 0]
print(py([1, 2, 3, 4, 5, 6]))

#7
def py(n):
    return ["Even" if i % 2 == 0 else "Odd" for i in n]
print(py([10, 15, 20, 25, 30]))

#8
def py(n):
    return [i for i in n if i != ""]
print(py(["Python", "", "Java", "", "SQL"]))

#9
def py(n):
    return [i * 2 for i in n if i > 50]
print(py([20, 40, 60, 80, 100]))

#10
def py(n):
    return [j for i in n for j in i]
print(py([[1, 2], [3, 4], [5, 6]]))

#11
def py(n):
    return [n * i for i in range(1, 11)]
print(py(5))

#12
def py(a, b):
    return [i for i in a if i in b]
print(py([10, 20, 30, 40], [30, 40, 50, 60]))

#13
def py(n):
    return [i for index, i in enumerate(n) if i not in n[:index]]
print(py([10, 20, 10, 30, 20, 40]))

#14
def py(a, b):
    return [(i, j) for i in a for j in b]
print(py([1, 2], [3, 4]))

#15
def py(n):
    return [i for i in n if i[0].lower() in "aeiou"]
print(py(["Apple", "Banana", "Orange", "Grapes", "Umbrella"]))
