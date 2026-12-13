
# 1. Remove a Prefix

s = "unhappy"
print(s.removeprefix("un"))


# 2. Remove a Suffix

s = "filename.txt"
print(s.removesuffix(".txt"))


# 3. Chain Multiple Methods

s = "hello python"
print(s.strip().upper())


# 4. Replace and Capitalize

s = "hello world"
print(s.replace("world", "python").title())


# 5. Count Overlapping-Looking Patterns

s = "aaaa"
print(s.count("aa"))


# 6. Find a Missing Substring

s = "pyhton"
print(s.find("z"))


# 7. Use index() to Find a Substring

s = "programming"
print(s.index("gram"))


# 8. Check if a String is ASCII

s = "Hello123"
print(s.isascii())


# 9. Reverse a String Using Slicing

s = input("Enter string: ")
print(s[::-1])


# 10. Count the Number of Words in a Sentence

s = "Python is easy to learn"
words = s.split()

print(words)
print(len(words))


# 11. Replace Spaces with Underscores

print(s.replace(" ", "_"))


# 12. Count Vowels Using count()

s = input("Enter string: ").lower()

letters = (
    s.count("a") +
    s.count("e") +
    s.count("i") +
    s.count("o") +
    s.count("u")
)

print(letters)


# 13. Reverse a String Using Slicing

s = "Python is easy"
print(s[::-1])


# 14. Reverse Every Word in a Sentence

s = "Python is easy"
words = s.split()
r = []

for i in words:
    r.append(i[::-1])

print(" ".join(r))


# 15. Reverse the Order of Words

s = "Python is easy"
word = s.split()

print(" ".join(word[::-1]))
print(len(word))


# 16. Count Consonants

s = input("Enter string: ").lower()

vowels = s.count("a") + s.count("e") + s.count("i") + s.count("o") + s.count("u")

consonants = sum(1 for ch in s if ch.isalpha() and ch not in "aeiou")

print(consonants)


# 17. Find How Many Digits are Present Using count()

s = input("Enter string: ")
count = 0

for digit in "0123456789":
    count += s.count(digit)

print(count)


# 18. Replace Vowels with *

s = input("Enter string: ")

s = s.replace("a", "*")
s = s.replace("e", "*")
s = s.replace("i", "*")
s = s.replace("o", "*")
s = s.replace("u", "*")

s = s.replace("A", "*")
s = s.replace("E", "*")
s = s.replace("I", "*")
s = s.replace("O", "*")
s = s.replace("U", "*")

print(s)


# 19. Check Whether a String is a Palindrome

s = input("Enter string: ")
print(s == s[::-1])


# 20. Check Palindrome Ignoring Case

s = input("Enter string: ").lower()
print(s == s[::-1])


# 21. Check Anagram Ignoring Case

s1 = input("Enter first string: ").lower()
s2 = input("Enter second string: ").lower()

print(sorted(s1) == sorted(s2))


# 22. Check Whether Two Strings are Anagrams

s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

print(sorted(s1) == sorted(s2))


# 23. Remove Spaces and Check Palindrome

s = input("Enter string: ")
s = s.replace(" ", "").lower()

print(s == s[::-1])
