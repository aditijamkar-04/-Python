
# 1. Find the Longest Word

s = input("Enter sentence: ")
words = s.split()

longest_word = ""

for w in words:
    if len(w) > len(longest_word):
        longest_word = w

print(longest_word)


# 2. Find the Shortest Word

s = input("Enter sentence: ")
words = s.split()

shortest_word = ""

if words:
    shortest_word = words[0]

    for w in words:
        if len(w) < len(shortest_word):
            shortest_word = w

print(shortest_word)


# 3. Count Each Character

s = input("Enter string: ")
seen = ""

for ch in s:
    if ch not in seen:
        print(ch, s.count(ch))
        seen += ch


# 4. Find the First Non-Repeating Character

s = input("Enter string: ")

for ch in s:
    if s.count(ch) == 1:
        print(ch)
        break
else:
    print("No non-repeating character found")


# 5. Find the First Repeating Character

s = input("Enter string: ")

for ch in s:
    if s.count(ch) > 1:
        print(ch)
        break
else:
    print("No repeating character found")


# 6. Remove Duplicate Characters

s = input("Enter string: ")
seen = ""

for ch in s:
    if ch not in seen:
        seen += ch

print(seen)


# 7. Count Vowels and Consonants

s = input("Enter string: ").lower()

for ch in s:
    if ch in "aeiou":
        print(ch, s.count(ch))
    elif ch.isalpha():
        print(ch, s.count(ch))


# 8. Count Total Vowels and Consonants

s = input("Enter string: ").lower()

vowels = 0
consonants = 0

for i in s:
    if i in "aeiou":
        vowels += 1
    elif i.isalpha():
        consonants += 1

print(vowels)
print(consonants)


# 9. Count Alphabets, Digits, and Special Characters

s = input("Enter string: ")

alphabets = 0
digits = 0
special_char = 0

for i in s:
    if i.isalpha():
        alphabets += 1
    elif i.isdigit():
        digits += 1
    else:
        special_char += 1

print(alphabets)
print(digits)
print(special_char)


# 10. Find the Most Frequent Character

s = input("Enter string: ")

max_char = 0
a = ""

for ch in s:
    count = s.count(ch)

    if count > max_char:
        max_char = count
        a = ch

print(a)
print(max_char)


# 11. Find the Least Frequent Character

s = input("Enter string: ")

min_char = len(s)
r = ""

for ch in s:
    count = s.count(ch)

    if count < min_char:
        min_char = count
        r = ch

print(r)
print(min_char)


# 12. Check Whether a String Contains Only Unique Characters

s = input("Enter string: ")

print(len(s) == len(set(s)))


# 13. Remove Duplicate Words from a Sentence

s = input("Enter sentence: ")
word = s.split()

d = []

for i in word:
    if i not in d:
        d.append(i)

print(" ".join(d))


# 14. Find the Second Longest Distinct Word

s = input("Enter sentence: ").split()

s.sort(key=len, reverse=True)

l = []

for i in s:
    if i not in l:
        l.append(i)

if len(l) >= 2:
    print(l[1])
else:
    print("Second longest word not found")


# 15. Count Words That Start with a Vowel

s = input("Enter sentence: ").split()

count = 0

for i in s:
    if i.lower().startswith(('a', 'e', 'i', 'o', 'u')):
        count += 1

print(count)


# 16. Extract All Digits from a String

s = input("Enter string: ")

digit = []

for i in s:
    if i.isdigit():
        digit.append(i)

print("".join(digit))


# 17. Extract All Alphabets

s = input("Enter string: ")

r = ""

for i in s:
    if i.isalpha():
        r += i

print(r)


# 18. Extract Special Characters

s = input("Enter string: ")

r = ""

for i in s:
    if not i.isalpha() and not i.isdigit():
        r += i

print(r)


# 19. Check Password Validity

password = input("Enter password: ")

if (
    len(password) >= 8
    and any(i.isalpha() for i in password)
    and any(i.isdigit() for i in password)
):
    print("Valid")
else:
    print("Not Valid")


# 20. Find the Number of Words Having More Than 5 Characters

s = input("Enter sentence: ").split()

count = 0

for i in s:
    if len(i) > 5:
        count += 1

print(count)


# 21. Check Whether a String is a Palindrome

s = input("Enter string: ")

print(s == s[::-1])


# 22. Find the Longest Palindrome Word

s = input("Enter sentence: ")
words = s.split()

longest = ""

for word in words:
    if word == word[::-1] and len(word) > len(longest):
        longest = word

print(longest)
