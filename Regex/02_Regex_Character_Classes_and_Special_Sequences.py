
import re

# 1. Match Python at the Beginning

string = "python is a simple language and Python is vast"
pattern = "python"

match = re.match(pattern, string)
print(match.group() if match else "Invalid")


# 2. Find All Occurrences of python

string = "python is a simple language and Python is vast"
pattern = "python"

print(re.findall(pattern, string))


# 3. Match python Followed by Zero or More 'n'

string = "python is a simple language and Python is vast"
pattern = "python*"

match = re.match(pattern, string)
print(match.group() if match else "Invalid")


# 4. Find python Followed by Zero or More 'n'

string = "python is a simple language and Python is vast"
pattern = "python*"

print(re.findall(pattern, string))


# 5. Find python Followed by One or More 'n'

string = "python is a simple language and Python is vast"
pattern = "python+"

print(re.findall(pattern, string))


# 6. Match python Followed by One or More 'n'

string = "python is a simple language and Python is vast"
pattern = "python+"

match = re.match(pattern, string)
print(match.group() if match else "Invalid")


# 7. Find All Uppercase and Lowercase Alphabets

string = "python is a simple language and Python is vast"
pattern = "[a-zA-Z]+"

print(re.findall(pattern, string))


# 8. Incorrect Character Class Example

string = "python is a simple language and Python is vast"

# [python|Python] means any one character from this set.
# It does NOT mean the words "python" or "Python".

pattern = "[python|Python]+"
print(re.findall(pattern, string))


# 9. Correct OR Operator Example

string = "python is a simple language and Python is vast"
pattern = "python|Python"

print(re.findall(pattern, string))


# 10. Find Numbers Using [0-9]+

string = "I have 12 apples and 20 books"
pattern = "[0-9]+"

print(re.findall(pattern, string))


# 11. Find Digits Using \d+

string = "juleus ceaser died in 20 oct 1945"
pattern = r"\d+"

print(re.findall(pattern, string))


# 12. Find Individual Digits Using \d

string = "i have $12.56"
pattern = r"\d"

print(re.findall(pattern, string))


# 13. Incorrect Pattern: /d+

string = "i have $12.56"
pattern = r"/d+"

result = re.findall(pattern, string)
print(result if result else "Invalid")


# 14. Find Lowercase Alphabets

string = "mayur@"
pattern = "[a-z]+"

print(re.findall(pattern, string))


# 15. Find Lowercase Alphabets Followed by @

string = "mayur@"
pattern = r"[a-z]+\@"

print(re.findall(pattern, string))


# 16. Incorrect Pattern: \$/d+

string = "i have $12.56"
pattern = r"\$/d+"

result = re.findall(pattern, string)
print(result if result else "Invalid")


# 17. Find All Numbers

string = "i have $12.56"
pattern = r"\d+"

print(re.findall(pattern, string))


# 18. Incorrect Pattern: /d+

string = "i have $12.56"
pattern = r"/d+"

match = re.match(pattern, string)
print(match.group() if match else "Invalid")


# 19. Incorrect Decimal Number Pattern

string = "i have $12.56"
pattern = r"\$\d+\./d+"

result = re.findall(pattern, string)
print(result if result else "Invalid")


# 20. Correct Decimal Number Pattern

string = "i have $12.56"
pattern = r"\$\d+\.\d+"

print(re.findall(pattern, string))


# 21. Find Dollar Amount Without Decimal

string = "$123"
pattern = r"\$\d+"

print(re.findall(pattern, string))


# 22. Find Dollar Amount With Decimal

string = "$123.64"
pattern = r"\$\d+\.\d+"

print(re.findall(pattern, string))


# 23. Match Dollar Amount at the Beginning

string = "i have $12.56"
pattern = r"\$\d+\.\d+"

match = re.match(pattern, string)
print(match.group() if match else "Invalid")


# 24. Match Dollar Amount at the Beginning

string = "$123.64"
pattern = r"\$\d+\.\d+"

match = re.match(pattern, string)
print(match.group() if match else "Invalid")


# 25. Find Email Username

string = "mayur63587@gmail.com"
pattern = r"[a-z0-9]+"

match = re.match(pattern, string)
print(match.group() if match else "Invalid")


# 26. Match Email Username Followed by @

string = "mayur63587@gmail.com"
pattern = r"[a-z0-9]+\@"

match = re.match(pattern, string)
print(match.group() if match else "Invalid")


# 27. Find Email Address

string = "mayur63587@gmail.com"
pattern = r"[a-z0-9]+\@[a-z]+\.[a-z]+"

print(re.findall(pattern, string))


# 28. Find a Domain-like String

string = "mayur.iitb67.nic.ac.in"
pattern = r"[a-z]+\.[a-z0-9]+\.[a-z]+\.[a-z]+\.[a-z]+"

print(re.findall(pattern, string))


# 29. Find Uppercase HTML Tag

string = "<HTML>"
pattern = r"\<[A-Z]+\>"

print(re.findall(pattern, string))


# 30. Match Four Words Separated by Spaces

string = "i have a pinapple"
pattern = r"[a-z]+\ [a-z]+\ [a-z]+\ [a-z]+"

print(re.findall(pattern, string))


# 31. Find a Specific Word

string = "i have a pinapple"
pattern = "pinapple"

print(re.findall(pattern, string))


# 32. Find Two Words Separated by 'and'

string = "i have a apple and pineapple"
pattern = r"\b\w+\s+and\s+\w+\b"

print(re.findall(pattern, string))


# 33. Find Two Words Separated by 'and'

string = "i have a apple and pineapple"
pattern = r"\w+\s+and\s+\w+"

print(re.findall(pattern, string))


# 34. Incorrect Character Class for Words

string = "i have a apple and pinapple"

# [apple|pinapple]+ matches individual characters.
# Correct approach: use alternation.

pattern = r"apple|pinapple"

print(re.findall(pattern, string))


# 35. Find Alphanumeric Characters Using \w+

string = "abcdefg890216"
pattern = r"\w+"

print(re.findall(pattern, string))


# 36. Find Special Characters Using \W+

string = "abcdefg890216#%$%$%"
pattern = r"\W+"

print(re.findall(pattern, string))


# 37. Find Email Parts Using \w+

string = "mayur63587@gmail.com"
pattern = r"\w+"

print(re.findall(pattern, string))


# 38. Find Email Parts Using \w and \W

string = "mayur63587@gmail.com"
pattern = r"\w+\W+\w+\W+\w+"

print(re.findall(pattern, string))


# 39. Find Email Address Using \w

string = "mayur63587@gmail.com"
pattern = r"\w+\@\w+\.\w+"

print(re.findall(pattern, string))


# 40. Find Email and Domain-like String Together

string = "mayur63587@gmail.com,mayur.iitb67.nic.ac.in"

pattern = r"\w+\@\w+\.\w+,\w+\.\w+\.\w+\.\w+\.\w+"

print(re.findall(pattern, string))
