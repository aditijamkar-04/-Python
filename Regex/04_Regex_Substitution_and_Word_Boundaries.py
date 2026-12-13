
import re

# 1. Replace Digits with #

# Expected: i have ## apples and # oranges

st2 = "i have 12 apples and 7 oranges"
pattern = r"\d"

print(re.sub(pattern, "#", st2))


# 2. Replace Non-Digits with #

st2 = "i have 12 apples and 7 oranges"
pattern = r"\D"

print(re.sub(pattern, "#", st2))


# 3. Match Zero to Two Occurrences of a

ss = "aa,a"
pattern = r"(a){0,2}"

print(re.findall(pattern, ss))


# 4. Find Whitespace Characters

st2 = "i have 12 apples and 7 oranges"
pattern = r"\s+"

print(re.findall(pattern, st2))


# 5. Remove All Zeros from a String

st3 = "192.0245.255.162"
pattern = "0"

print(re.sub(pattern, "", st3))


# 6. Remove All Zeros from a String

st3 = "192.0245.2550.162"
pattern = "0"

print(re.sub(pattern, "", st3))


# 7. Remove All Zeros from a String

st3 = "192.0245.0255.0162"
pattern = "0"

print(re.sub(pattern, "", st3))


# 8. Find cat in a String

st4 = "cat catlong babycat"
pattern = "cat"

print(re.findall(pattern, st4))


# 9. Remove cat from a String

st4 = "cat catlong babycat"
pattern = "cat"

print(re.sub(pattern, "", st4))


# 10. Extract First Word Using a Group

st4 = "cat catlong babycat"
pattern = r"(\w+)"

match = re.search(pattern, st4)

if match:
    print(match.group(1))
else:
    print("Invalid")


# 11. Find All Words

st4 = "cat catlong babycat"
pattern = r"[\w]+"

print(re.findall(pattern, st4))


# 12. Match cat Followed by One t and Whitespace

st4 = "cat catlong babycat"
pattern = r"cat{1}\s"

print(re.findall(pattern, st4))


# 13. Match ca Followed by Two t Characters and Whitespace

st4 = "cat catlong babycat"
pattern = r"cat{2}\s"

result = re.findall(pattern, st4)
print(result if result else "Invalid")


# 14. Invalid Quantifier Example

st4 = "cat catlong babycat"

# Empty quantifier braces are not a meaningful repetition count.
# Display Invalid instead of executing an unintended pattern.

pattern = "cat{}\\s"
print("Invalid")


# 15. Match cat Followed by Whitespace

st4 = "cat catlong babycat"
pattern = r"cat\s"

print(re.findall(pattern, st4))


# 16. Find Exact Word cat Using Word Boundary

st4 = "cat catlong babycat"
pattern = r"\bcat\b"

print(re.findall(pattern, st4))


# 17. Find Words Starting with cat

st4 = "cat catlong babycat"
pattern = r"\bcat"

print(re.findall(pattern, st4))


# 18. Find Exact Word apple

st6 = "i have a apple and pineapple"

# Use raw string to make \b work as a regex word boundary.

pattern = r"\bapple\b"

print(re.findall(pattern, st6))


# 19. Incorrect: Remove Every Zero

st3 = "192.0240.255.162"
pattern = "0"

print(re.sub(pattern, "", st3))


# 20. Remove Zero Only at a Word Boundary

st3 = "192.0240.255.162"
pattern = r"\b0"

print(re.sub(pattern, "", st3))


# 21. Remove Leading Zeros from Each Number Group

st3 = "00192.0240.255.0162"
pattern = r"\b0+"

print(re.sub(pattern, "", st3))
