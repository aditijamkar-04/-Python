"""
Dictionary :
It is a collection of key-value pairs which stores data
EX:
student = {
    "name": "Aditi",
    "age": 21,
    "marks": 85
}

Questions:
Q1. Access Dictionary Values
Print the name and salary using dictionary keys.
Q2. Add a New Key
Add "city": "Pune" to the dictionary and return the updated dictionary.
Q3. Update a Value
Update the salary from 25000 to 40000.
Q4. Count Dictionary Elements
Find the total number of key-value pairs.
Q5. Check Whether a Key Exists
Check whether "age" exists in the dictionary. Return True or False.
Q6. Remove a Specific Key
Remove "age" from the dictionary and return the updated dictionary.
Q7. Find the Sum of All Values
Find the sum of all numeric values in the dictionary.
Q8. Find the Maximum Value
Find the largest value without using max().
Q9. Count Even and Odd Values
Count how many dictionary values are even and how many are odd.
Q10. Find the Key with the Highest Value
Q11. Create a Dictionary from Two Lists
Q12. Reverse a Dictionary
Swap keys and values.
Q13. Merge Two Dictionaries
If the same key exists in both dictionaries, keep the value from the second dictionary.
Q14. Find Common Keys
Find keys present in both dictionaries.
Q15. Count Frequency of Elements
Create a dictionary containing the frequency of each element in the list.

"""

#1
def py(d):
  return d["name"], d["salary"]
d = {"name": "Rahul", "salary": 30000, "age": 25}
print(py(d))

#2
def py(d):
    d["city"] = "Pune"
    return d
d = {"name": "Amit", "age": 24}
print(py(d))

#3
def py(d):
    d["salary"] = 40000
    return d
d = {"name": "Priya", "salary": 25000}
print(py(d))

#4
def py(d):
  return len(d)
d = {"name": "Raj", "age": 22, "city": "Mumbai", "course": "AI"}
print(py(d))

#5
def py(d):
    return "age" in d
d = {"name": "Rahul", "age": 25, "salary": 30000}
print(py(d))

#6
def py(d):
    d.pop("age")
    return d
d = {"name": "Amit", "age": 24, "city": "Pune"}
print(py(d))

#7
def py(d):
    total = 0
    for i in d.values():
        total += i
    return total
d = {"a": 10, "b": 20, "c": 30, "d": 40}
print(py(d))

#8
def py(d):
    largest = 0
    for i in d.values():
        if i > largest:
            largest = i
    return largest
d = {"Math": 85, "Science": 92, "English": 78, "Python": 95}
print(py(d))

#9
def py(d):
    even = 0
    odd = 0
    for i in d.values():
        if i % 2 == 0:
            even += 1
        else:
            odd += 1
    return even, odd
d = {"a": 10, "b": 15, "c": 20, "d": 25, "e": 30}
print(py(d))

#10
def py(d):
    largest = 0
    result = ""
    for i in d:
        if d[i] > largest:
            largest = d[i]
            result = i
    return result
d = {"Math": 85, "Science": 92, "English": 78, "Python": 95}
print(py(d))

#11
def py(a, b):
    d = {}
    for i in range(len(a)):
        d[a[i]] = b[i]
    return d
a = ["name", "age", "city"]
b = ["Rahul", 25, "Pune"]
print(py(a, b))

#12
def py(d):
    result = {}
    for i in d:
        result[d[i]] = i
    return result
d = {"a": 10, "b": 20, "c": 30}
print(py(d))

#13
def py(a, b):
    result = a.copy()
    result.update(b)
    return result
a = {"a": 10, "b": 20}
b = {"b": 30, "c": 40}
print(py(a, b))

#14
def py(a, b):
    result = set()
    for i in a:
        if i in b:
            result.add(i)
    return result
a = {"name": "Rahul", "age": 25, "city": "Pune"}
b = {"name": "Amit", "salary": 30000, "city": "Mumbai"}
print(py(a, b))

#15
def py(n):
    result = {}
    for i in n:
        if i in result:
            result[i] += 1
        else:
            result[i] = 1
    return result
n = [10, 20, 10, 30, 20, 10, 40, 30]
print(py(n))
