
# 1. Find Length of a String — len()

s = "Python"
print(len(s))


# 2. Convert String to Uppercase — upper()

s = "hello"
print(s.upper())


# 3. Convert String to Lowercase — lower()

s = "PYTHON"
print(s.lower())


# 4. Convert String to Title Case — title()

s = "hello world python"
print(s.title())


# 5. Capitalize First Character — capitalize()

s = "hello world"
print(s.capitalize())


# 6. Count Character Occurrences — count()

s = "banana"
print(s.count("a"))


# 7. Find First Occurrence — find()

s = "hello"
print(s.find("l"))


# 8. Find Index of a Substring — index()

s = "hello"
print(s.index("e"))


# 9. find() vs index()

s = "hello"
print(s.find("z"))


# 10. index() Gives an Error if Substring is Not Found

# print(s.index("z"))       # ValueError


# 11. Replace a Substring — replace()

s = "I like Java"
print(s.replace("Java", "Python"))


# 12. Replace a Limited Number of Occurrences

s = "cat cat cat"
print(s.replace("cat", "dog", 1))


# 13. Split a String — split()

s = "apple banana mango"
print(s.split())


# 14. Split a String Without Specifying a Separator

s = "apple,banana,mango"
print(s.split())


# 15. Split Using a Specific Character

s = "apple,banana,mango"
print(s.split(","))


# 16. Join a List of Strings — join()

words = ["I", "love", "Python"]
print(" ".join(words))


# 17. Join Using Hyphen

words = ["A", "B", "C"]
print("-".join(words))


# 18. Join Characters Using a Separator

s = '-'
print(s.join('ABC'))


# 19. Remove Characters from Both Ends — strip()

s = "***hello***"
print(s.strip("*"))

# strip() removes specified characters from both ends.
# It does not remove characters from the middle.


# 20. Check Starting Characters — startswith()

s = "Python programming"
print(s.startswith("Python"))


# 21. Check Incorrect Starting Characters

print(s.startswith("Java"))


# 22. Check Ending Characters — endswith()

s = "hello.py"
print(s.endswith(".py"))


# 23. Check Incorrect Ending Characters

print(s.endswith(".java"))


# 24. Check Whether a String Contains Only Alphabets — isalpha()

s = "Python"
print(s.isalpha())


# 25. Check isalpha() with Numbers

s = "Python123"
print(s.isalpha())


# 26. Check Whether a String Contains Only Digits — isdigit()

s = "12345"
print(s.isdigit())


# 27. Check isdigit() with Alphabets

s = "123abc"
print(s.isdigit())


# 28. Check Whether a String is Alphanumeric — isalnum()

s = "Python123"
print(s.isalnum())


# 29. Check isalnum() with Spaces

s = "Python 123"
print(s.isalnum())


# 30. Check Whether a String Contains Only Whitespace — isspace()

s = "   "
print(s.isspace())


# 31. Check isspace() with Alphabets

s = "hello"
print(s.isspace())


# 32. Check Whether a String Contains Only Lowercase Letters — islower()

s = "python"
print(s.islower())


# 33. Check Whether a String Contains Only Uppercase Letters — isupper()

s = "PYTHON"
print(s.isupper())
