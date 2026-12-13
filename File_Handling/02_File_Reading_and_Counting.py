
import re


# 1. Read File Content

f1 = open("myfile.txt", "r")

print(f1.read())

f1.close()


# 2. Count Number of Characters in a File

f1 = open("myfile.txt", "r")

data = f1.read()

count = 0

for i in data:
    count += 1

print("Number of characters:", count)

f1.close()


# 3. Count Number of Words in a File

f1 = open("myfile.txt", "r")

data = f1.read()

count = 0

word = data.split()

for i in word:
    count += 1

print("Number of words:", count)

f1.close()


# 4. Count Number of Vowels and Consonants in a File

f1 = open("myfile.txt", "r")

data = f1.read()

vowels = 0
consonants = 0

for ch in data.lower():
    if ch in "aeiou":
        vowels += 1
    elif ch.isalpha():
        consonants += 1

print("Vowels:", vowels)
print("Consonants:", consonants)

f1.close()


# 5. Read File Content Using readlines()

f5 = open("myfile.txt", "r")

lines = f5.readlines()

print(lines)

f5.close()


# 6. Count Number of Words in Each Line

f5 = open("myfile.txt", "r")

lines = f5.readlines()

for line in lines:
    words = re.findall(r"\w+", line)
    print(len(words))

f5.close()


# 7. Find Maximum and Minimum Length Words in a File

f5 = open("myfile.txt", "r")

data = f5.read()

words = data.split()

if words:
    max_word = words[0]
    min_word = words[0]

    for word in words:
        if len(word) > len(max_word):
            max_word = word

        if len(word) < len(min_word):
            min_word = word

    print("Maximum length word:", max_word)
    print("Minimum length word:", min_word)
else:
    print("File is empty.")

f5.close()
