
import re

# Regex = Regular Expression
# Used to find specific patterns in text.
#
# Applications:
# 1. Data Extraction
# 2. Text Cleaning
# 3. Validation
# 4. Masking
#
# re.match()    -> Matches pattern at the beginning.
# re.search()   -> Searches anywhere in the string.
# re.findall()  -> Returns all matching results.


# 1. Match Any Single Character (.)

string = "fan"
pattern = "."

match = re.match(pattern, string)
print(match.group() if match else "Invalid")


# 2. Match Two Characters

string = "fan"
pattern = ".."

match = re.match(pattern, string)
print(match.group() if match else "Invalid")


# 3. Match Three Characters

string = "fan"
pattern = "..."

match = re.match(pattern, string)
print(match.group() if match else "Invalid")


# 4. Zero or More Occurrences (*)

string = "aaaaaa"
pattern = "a*"

match = re.match(pattern, string)
print(match.group() if match else "Invalid")


# 5. Zero or More Occurrences with No Matching Character

string = "bbbbbb"
pattern = "a*"

match = re.match(pattern, string)
print(match.group() if match else "Invalid")
# Output is an empty string because * allows zero occurrences.


# 6. One or More Occurrences (+)

string = "bbbbbb"
pattern = "a+"

match = re.match(pattern, string)
print(match.group() if match else "Invalid")


# 7. One or More Occurrences

string = "aaaaaa"
pattern = "a+"

match = re.match(pattern, string)
print(match.group() if match else "Invalid")


# 8. Match a Single Character from [a]

string = "abababa"
pattern = "[a]"

match = re.match(pattern, string)
print(match.group() if match else "Invalid")


# 9. Match a or b

string = "abababa"
pattern = "[ab]"

match = re.match(pattern, string)
print(match.group() if match else "Invalid")


# 10. Match a or b When String Starts with b

string = "bababa"
pattern = "[ab]"

match = re.match(pattern, string)
print(match.group() if match else "Invalid")


# 11. Match One or More a or b Characters

string = "abababa"
pattern = "[ab]+"

match = re.match(pattern, string)
print(match.group() if match else "Invalid")


# 12. Match One or More a Characters

string = "abababa"
pattern = "[a]+"

match = re.match(pattern, string)
print(match.group() if match else "Invalid")


# 13. Match a Followed by One or More b Characters

string = "abababa"
pattern = "ab+"

match = re.match(pattern, string)
print(match.group() if match else "Invalid")


# 14. Find All Matching a or b Characters

string = "abababa"
pattern = "[ab]+"

print(re.findall(pattern, string))


# 15. Match Zero or More a or b Characters

string = "abababa"
pattern = "[ab]*"

match = re.match(pattern, string)
print(match.group() if match else "Invalid")


# 16. Find All Zero or More a or b Matches

string = "abababa"
pattern = "[ab]*"

print(re.findall(pattern, string))


# 17. Find One or More b Characters

string = "abababbbbbbbb"
pattern = "[b]+"

print(re.findall(pattern, string))


# 18. Find Zero or More b Characters

string = "abababbbbbbbb"
pattern = "[b]*"

print(re.findall(pattern, string))


# 19. Find All Lowercase Alphabets

string = "abcdefghijklmnopqrstuvwxyz"
pattern = "[a-z]+"

print(re.findall(pattern, string))


# 20. Match All Lowercase Alphabets at the Beginning

string = "abcdefghijklmnopqrstuvwxyz"
pattern = "[a-z]+"

match = re.match(pattern, string)
print(match.group() if match else "Invalid")


# 21. Match Zero or More Lowercase Alphabets

string = "abcdefghijklmnopqrstuvwxyz"
pattern = "[a-z]*"

match = re.match(pattern, string)
print(match.group() if match else "Invalid")
