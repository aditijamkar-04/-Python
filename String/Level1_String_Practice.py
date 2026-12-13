
# 1. Find Length of a String

text = input("Enter string: ")
print(len(text))


# 2. Convert String to Uppercase

text = input("Enter string: ")
print(text.upper())


# 3. Convert String to Lowercase

text = input("Enter string: ")
print(text.lower())


# 4. Count a Character

text = input("Enter string: ")
ch = input("Enter character: ")
print(text.count(ch))


# 5. Find Length of String Using Loop

text = input("Enter string: ")
count = 0

for i in str(text):
    count += 1

print(count)


# 6. Check Whether a Word Exists

text = input("Enter string: ")
word = input("Enter word: ")

if word in text:
    print("Found")
else:
    print("Not Found")


# 7. Reverse a String

text = input("Enter string: ")
print(text[::-1])


# 8. Check String Palindrome

text = input("Enter string: ")

if text == text[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")


# 9. Count Vowels and Consonants

text = input("Enter string: ")

vowels = 0
consonants = 0

for ch in text:
    if ch in "aeiouAEIOU":
        vowels += 1
    elif ch.isalpha():
        consonants += 1

print("Vowels:", vowels)
print("Consonants:", consonants)


# 10. Swap Uppercase and Lowercase

text = "PytHoN"
print(text.swapcase())


# 11. Remove Spaces from Both Ends

a = " hello "
print(a.strip())


# 12. Remove Spaces from the Right

print(a.rstrip())


# 13. Find the First Position

s = "programming"
print(s.find("g"))


# 14. Find the Last Position

print(s.rfind("g"))


# 15. Find a Substring from a Given Position

s = "banana"
print(s.find("a", 2))


# 16. Count a Substring

s = "abababa"
print(s.count("aba"))


# 17. Check Whether a String Contains Only Whitespace

s = " "
print(s.isspace())


# 18. Check Title Case

s = "Hello World"
print(s.istitle())


# 19. Check Whether a String is a Valid Identifier

s = "user_name"
print(s.isidentifier())


# 20. Check Whether a String Contains Printable Characters

s = "Hello 123"
print(s.isprintable())


# 21. Check Whether a String is Decimal

s = "12345"
print(s.isdecimal())


# 22. Center a String with Padding

s = "Python"
print(s.center(12, '*'))


# 23. Left-align a String

s = "hi"
print(s.ljust(6, "-"))


# 24. Right-align a String

s = "hi"
print(s.rjust(6, "-"))


# 25. Pad a Number with Zeros

s = "42"
print(s.zfill(5))


# 26. Partition at a Separator

s = "name:Raha"
print(s.partition(':'))


# 27. Partition from the Right

s = "a-b-c"
print(s.rpartition('-'))
