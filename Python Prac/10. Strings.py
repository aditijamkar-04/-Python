"""
Python – Strings:
string is the collection of characters. A string can be in single quotes and double quotes as well 
EX: name = "Python"
Indexing:
0   1   2   3   4   5
P   Y   T   H   O   N
-6 -5  -4  -3  -2  -1
Slicing:
string[start:step:end]

String Methods:
upper(),lower(),title(),capitalize(),strip(),replace(),find(),count(),split(),join()

Questions:
Q1. Count Characters
 Write a function to count the total number of characters in a given string without using len().
Q2. Count Vowels and Consonants
Q3. Reverse a String
 Write a function to reverse a string without using slicing ([::-1]).
Q4. Check Palindrome String
 Write a function to check whether a given string is a palindrome.
Q5. Count Frequency of Each Character
Write a function to count how many times each character appears in a string. Do not use count().
Q6. Remove Spaces from a String
Write a function to remove all spaces from a given string without using replace().
Q7. Find the First and Last Character
Write a function to return the first and last character of a string without directly using negative indexing.
Q8. Count Words in a String
Write a function to count the total number of words in a sentence without using split()
Q9. Check Anagram Strings
Q10. Reverse Each Word
Write a function to reverse each word in a sentence without reversing the word order.
Q11. Find the Most Frequent Character
Write a function to find the character that appears most frequently in a string without using max() or count().
Q12. Remove Duplicate Characters
Write a function to remove duplicate characters from a string while maintaining the original order.
Q13. Check Only Alphabets
Write a function to check whether a string contains only alphabets without using isalpha().
Q14. Convert First Letter of Each Word to Capital
Write a function to capitalize the first letter of every word without using title().
Q15. Check String Rotation
Write a function to check whether one string is a rotation of another string.

"""


#1
def py(n):
  count=0
  for i in n:
    count+=1
  return count
n = "Python Programming"
print(py(n))

#2
def py(n):
  vowels=0
  cons=0
  for i in n:
    if i in "aeiouAEIOU":
      vowels+=1
    elif i.isalpha():
      cons+=1
  return vowels,cons
n = "Hello Python"
print(py(n))

#3
def py(n):
  rev=""
  for i in n:
      rev=i+rev
  return rev
n = "Python"
print(py(n))

#4
def py(n):
  rev=""
  for i in n:
      rev=i+rev
  if n == rev:
      return "Palindrome"
  else:
      return "Not Palindrome"
n = "madam"
print(py(n))

#5
def py(s):
  seen=""
  for i in s:
    if i not in seen:
      print(i,s.count(i))
      seen+=i
s = "programming"
print(py(s))

#6
def py(n):
    s = ""
    for i in n:
        if i != " ":
            s += i
    return s
n = "Python is easy to learn"
print(py(n))

#7
def py(n):
  first=n[0]
  last=n[len(n)-1]
  return first,last
n = "Programming"
print(py(n))

#8
def py(n):
    count = 0
    space = True
    for i in n:
        if i != " " and space:
            count += 1
        if i == " ":
            space = True
        else:
            space = False
    return count
n = "Python is easy to learn"
print(py(n))

#9
def py(a, b):
  if sorted(a)==sorted(b):
    return "anagram"
  else:
    return "not anagram"
a = "listen"
b = "silent"
print(py(a, b))

#10
def py(n):
    s = n.split()
    r = []
    for i in s:
        rev = ""
        for j in i:
            rev = j + rev
        r.append(rev)
    return " ".join(r)
n = "Python is easy"
print(py(n))

#11
def py(s):
    seen = ""
    maximum = 0
    result = ""
    for i in s:
        if i not in seen:
            count = s.count(i)
            if count > maximum:
                maximum = count
                result = i
            seen += i
    return result
s = "programming"
print(py(s))

#12
def py(n):
    d = ""
    for i in n:
        if i not in d:
            d += i
    return d
n = "programming"
print(py(n))

#13
def py(n):
    result = True
    for i in n:
        if not (('a' <= i <= 'z') or ('A' <= i <= 'Z')):
            result = False
    return result
n = "PythonProgramming"
print(py(n))

#14
def py(n):
    words = n.split()
    result = []
    for i in words:
        word = i[0].upper() + i[1:]
        result.append(word)
    return " ".join(result)
n = "python programming is interesting"
print(py(n))

#15
def py(a, b):
    if len(a) == len(b) and b in (a + a):
        return "Rotation"
    else:
        return "Not Rotation"
a = "ABCD"
b = "CDAB"
print(py(a, b))
